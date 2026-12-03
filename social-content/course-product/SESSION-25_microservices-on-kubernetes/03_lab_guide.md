# Session 25 lab guide: Microservices on Kubernetes

Companion to `02_script.md`. The script teaches the ideas; this guide is the hands-on sheet you keep open next to your terminal. Every command here was run for real unless a box says otherwise, and the outputs shown are what we saw. Yours will differ in names, IPs, hashes and times.

| | |
|---|---|
| **Time** | Part A 15 min, Part B 60 min, Part C 40 min, Part D 60 min |
| **Cost** | Free. A local `kind` cluster plus a few small containers. Delete the cluster at the end. |
| **Skill check before you start** | Sessions 21 to 24: images, pods, Deployments, Services, namespaces, `kubectl apply`. |

## Ticket ATITHI-025: the Atithi services running together on Kubernetes

**Client asks (Mrs. Mehta):** "Sale wale din bhi site chalni chahiye, aur koi booking gum nahi honi chahiye."

**Constraints:** namespace for the app; images built from `lab_files/app`; Postgres with a persistent volume; resource requests and limits; only `bookings` may reach the database; delete everything at the end (on a cloud cluster the disks and the load balancer bill).

**Deliver:** `web`, `rooms` and `bookings` services plus Postgres, reachable by service name and through one Ingress, with data that survives a pod restart.

**Done when** (what we saw; the last column is the real GKE Autopilot result where we ran it):

| Check | How | Expected |
|---|---|---|
| Data survives | insert rows, `kubectl delete pod` the Postgres pod, count again | same rows (we saw `2` before and after) |
| A disk is created | `kubectl get pvc` | `Bound` (about 26 s on GKE) |
| Disk can grow, not shrink | patch the PVC from `1Gi` to `3Gi`, restart the pod | `df` shows `3.0G`; shrinking is refused |
| A limit holds | a busy loop in a pod with a `250m` CPU limit | CPU stays near `250m` and the pod is throttled, not killed |
| Pod is locked down | `securityContext` | `uid=10001`, writing `/x` gives `Read-only file system` |
| Only bookings reaches Postgres | default-deny plus one allow policy, test from `web` | `web` cannot connect; `bookings` can |
| Three paths work | `curl` through the Ingress to `/`, `/api/rooms/`, `/api/bookings/` | `200` on each (on GKE use the annotation, not `ingressClassName: gce`) |

The handover note is in Part D, before "Clean up".

## The picture

![Diagram: the Atithi services (web, rooms-service, bookings-service, postgres with a volume claim) inside the atithi namespace, reached through Traefik](diagrams/atithi-on-kubernetes.png)

Keep this open while you work. It shows what the lab builds: the guest comes in through the Ingress (Traefik), each path goes to one service, `bookings-service` calls `rooms-service` and the database, and a default-deny policy closes the namespace except for the doors drawn. The editable source is `diagrams/atithi-on-kubernetes.svg` (open it in a browser). It is drawn from the manifests in `lab_files/k8s/`, not from a screenshot.

---

## Before you start

You need Docker, `kubectl`, `kind` and `helm`. We tested with Docker `29.8.2` (Docker Desktop, Mac, arm64), `kubectl` `v1.36.1`, `kind` `v0.33.0` (Kubernetes `v1.37.0` nodes) and Helm `v4.3.2`. Check: `kind version`, `helm version --short`.

Files are in `lab_files/`:

- `app/`: one small Flask image that plays every Atithi service (`SERVICE_NAME` picks the role). Routes: `/health`, `/api/<service>/`, `/api/<service>/health`, and `/leak` (allocates 10 MB per call, to show a memory limit). The `bookings` role calls `rooms-service` with a 2 second timeout and two short retries.
- `k8s/`: numbered manifests `00` to `60`.
- `chart/atithi/`: a small Helm chart.
- `kind-3nodes.yaml`: one control plane and two workers, cluster name `lab25`.

Build the image, make the cluster, load the image:

```bash
docker build -t atithi-demo:1.0 lab_files/app
kind create cluster --name lab25 --config lab_files/kind-3nodes.yaml
kind load docker-image atithi-demo:1.0 --name lab25
kubectl config current-context
```

Expected: context `kind-lab25`, three nodes `Ready`. The `atithi-demo:1.0` image is built from `python:3.12-slim` and does **not** contain `wget` or `curl`, so for HTTP checks from inside the cluster we use a separate busybox pod (called `tester` below).

> **A `kind load` problem we hit.** `kind load docker-image postgres:16` (and `nginx:alpine`) **failed** with `ctr: content digest sha256:...: not found`. Images you build yourself load fine, but multi-platform images pulled from Docker Hub failed on our Docker setup (the one that uses Docker's containerd image store). You do not need to load them: the cluster nodes pull `postgres:16`, `nginx:alpine` and `busybox:1.36` themselves.

Make the namespace and the test pod:

```bash
kubectl apply -f lab_files/k8s/00-namespace.yaml
kubectl run tester -n atithi --image=busybox:1.36 --restart=Never -- sleep 3600
```

---

## Part A: design exercise (Episode 1)

No commands. Fill the table from the script for five services (`web`, `rooms`, `bookings`, `payments`, `notifications`): port, depends on, stateful or not, what breaks if it is down. Then tick the three 12-factor rules for each one. Check your answers against the lab app: it reads its settings from environment variables, writes its logs to the console and not to a file (gunicorn does this), and keeps nothing in the process that it cannot lose (the `/leak` route is the deliberate exception).

---

## Part B: config, budget, probes and calls (Episode 2)

**Goal:** give the containers settings and limits, then break each one on purpose and read what Kubernetes says.

### B1. ConfigMap and Secret

```bash
kubectl create configmap rooms-config -n atithi --from-literal=APP_MODE=demo --from-literal=ROOMS_PER_PAGE=20
kubectl create secret generic bookings-db -n atithi --from-literal=POSTGRES_PASSWORD=practice-only
kubectl get secret bookings-db -n atithi -o jsonpath='{.data.POSTGRES_PASSWORD}'; echo
kubectl get secret bookings-db -n atithi -o jsonpath='{.data.POSTGRES_PASSWORD}' | base64 --decode; echo
```

Expected: `cHJhY3RpY2Utb25seQ==` and then `practice-only`. That is "encoding, not encryption" in two lines: anyone who may read the Secret can decode it. The password here is practice-only; never put a real one in a file you commit.

### B1b. Production Secrets: base64 is not protection (tested on GKE Standard)

A Kubernetes Secret is only base64, as B1 showed. On a managed cluster the next step is to keep the value **outside** Kubernetes and mount it into the pod only for the service account that is allowed to read it. We tested this on a GKE Standard cluster created with `--workload-pool PROJECT_ID.svc.id.goog` and `--enable-secret-manager` (the Secret Manager add-on). The values below are fake.

```bash
printf 'lab-fake-sm-value-456' | gcloud secrets create atithi-lab-db-password --replication-policy=automatic --data-file=-
kubectl create namespace secrets-gke
kubectl create serviceaccount app-ok -n secrets-gke
kubectl create serviceaccount app-denied -n secrets-gke
PN=$(gcloud projects describe PROJECT_ID --format='value(projectNumber)')
gcloud secrets add-iam-policy-binding atithi-lab-db-password --role roles/secretmanager.secretAccessor \
  --member "principal://iam.googleapis.com/projects/$PN/locations/global/workloadIdentityPools/PROJECT_ID.svc.id.goog/subject/ns/secrets-gke/sa/app-ok"
kubectl apply -f secretproviderclass-and-pods.yaml      # in _lab_tools/k8s-extras/gke-secret-manager/ (replace PROJECT_ID)
kubectl exec -n secrets-gke app-ok -- cat /var/secrets/db-password.txt
kubectl get pod app-denied -n secrets-gke
kubectl get secrets -n secrets-gke
```

What we saw (2026-11-30):

- A normal Secret `kubectl get secret ... | base64 --decode` printed the value straight back.
- **`app-ok`** was `Running` and the file held `lab-fake-sm-value-456`.
- **`app-denied`** stayed `ContainerCreating` with a `FailedMount` event (`failed to mount secrets store objects`): the service account had no grant, so the value never reached the pod.
- `kubectl get secrets` listed no Secret for it: the value lives only in Secret Manager and the pod's mounted file.
- **Rotation is not automatic by default.** We added version 2 of the secret and polled the running pod for about 3 minutes: the file still held version 1. A **restarted pod** read the new value (`latest`). Automatic rotation is a separate add-on option that we did not enable.

Clean up: `kubectl delete namespace secrets-gke` and `gcloud secrets delete atithi-lab-db-password`. Not tested: encrypting Kubernetes Secrets in etcd with your own Cloud KMS key (a key ring cannot be deleted afterwards), the rotation option, the same on EKS (Secrets Manager) or AKS (Key Vault), and a secret read by a pod through the API instead of a mounted file.

### B2. `rooms-service` with config, resources and probes

```bash
kubectl apply -f lab_files/k8s/10-rooms.yaml
kubectl rollout status deployment/rooms-service -n atithi
kubectl wait -n atithi --for=condition=Ready pod/tester --timeout=90s
kubectl exec -n atithi tester -- wget -qO- http://rooms-service:5000/api/rooms/
kubectl exec -n atithi tester -- wget -qO- http://rooms-service.atithi.svc.cluster.local:5000/health
```

Expected (ours): `{"mode":"demo","per_page":"20","service":"rooms"}` (the ConfigMap values came in through `envFrom`), then `ok`. Both the short and the full DNS name work from inside the same namespace. Read `lab_files/k8s/10-rooms.yaml` once: `envFrom`, `resources` (requests and limits), a `readinessProbe` and a `livenessProbe`, both on `/health`.

### B3. A changed ConfigMap does not change running pods

```bash
P=$(kubectl get pods -n atithi -l app=rooms -o name | head -1)
echo "pod env now: $(kubectl exec -n atithi $P -- printenv APP_MODE)"
kubectl patch configmap rooms-config -n atithi --type merge -p '{"data":{"APP_MODE":"holiday"}}'
sleep 10
echo "ConfigMap says: $(kubectl get cm rooms-config -n atithi -o jsonpath='{.data.APP_MODE}')"
echo "same pod, env after 10 s: $(kubectl exec -n atithi $P -- printenv APP_MODE)"
kubectl rollout restart deployment/rooms-service -n atithi
kubectl rollout status deployment/rooms-service -n atithi
for p in $(kubectl get pods -n atithi -l app=rooms --no-headers | awk '$3=="Running"{print $1}'); do echo "$p $(kubectl exec -n atithi $p -- printenv APP_MODE)"; done
```

Expected (ours): the ConfigMap says `holiday`, the same pod still says the old value, and after the restart the new pods say `holiday`. **Check pods by name after the restart.** In our first attempt we picked "the first running pod" right after the rollout and read an old pod that was still terminating. It showed the old value, and we nearly drew the wrong conclusion.

The same change as a **mounted file** is different. We mounted `rooms-config` into a busybox pod at `/config` and changed the value: the file showed the new value within **about 5 seconds**. (The script says "kuch der mein". Ours was fast. The application still has to re-read the file.)

### B4. Memory limit: `OOMKilled`, exit 137

The Deployment has a 128 MiB limit. Call `/leak` until the pod dies:

```bash
P=$(kubectl get pods -n atithi -l app=rooms --no-headers | awk '$3=="Running"{print $1}' | head -1)
IP=$(kubectl get pod $P -n atithi -o jsonpath='{.status.podIP}')
for i in $(seq 1 16); do kubectl exec -n atithi tester -- wget -qO- -T3 http://$IP:5000/leak || break; done
sleep 5
kubectl get pod $P -n atithi
kubectl get pod $P -n atithi -o jsonpath='{.status.containerStatuses[0].lastState.terminated.reason} exit={.status.containerStatuses[0].lastState.terminated.exitCode}{"\n"}'
```

Expected (ours): `holding 10 MB` up to `holding 90 MB`, then the next call fails (`command terminated with exit code 1`, the connection died). Then `1/1 Running 1` (the same pod name, one restart) and `OOMKilled exit=137`. The process reached the limit at roughly 90 to 100 MB of leaks plus Python's own baseline.

### B5. LimitRange and ResourceQuota

```bash
kubectl apply -f lab_files/k8s/20-limitrange.yaml
kubectl run noresources -n atithi --image=busybox:1.36 -- sleep 600
kubectl get pod noresources -n atithi -o jsonpath='{.spec.containers[0].resources}'; echo
kubectl delete pod noresources -n atithi --wait=false
```

Expected: `{"limits":{"cpu":"500m","memory":"256Mi"},"requests":{"cpu":"100m","memory":"64Mi"}}`. The pod asked for nothing and got the LimitRange defaults.

Now the budget, a quota of four pods in the namespace:

```bash
kubectl apply -f lab_files/k8s/21-quota.yaml
kubectl describe quota wing-budget -n atithi | tail -4
kubectl scale deployment rooms-service -n atithi --replicas=5
sleep 6
kubectl get deploy rooms-service -n atithi
RS=$(kubectl get rs -n atithi -l app=rooms -o jsonpath='{.items[?(@.spec.replicas==5)].metadata.name}')
kubectl describe rs $RS -n atithi | grep -E 'FailedCreate|Warning'
kubectl scale deployment rooms-service -n atithi --replicas=2
```

What we saw: `pods 3 4` before the scale; then `rooms-service 3/5 3 3` (only three of five pods exist, because the `tester` pod uses one of the four), a `ReplicaFailure True FailedCreate` condition, and this event: `Error creating: pods "rooms-service-..." is forbidden: exceeded quota: wing-budget, requested: pods=1, used: pods=4, limited: pods=4`. The pods were never created, so there is nothing `Pending` to look at. The error is on the **ReplicaSet**, not on a pod.

The rule about requests, tested the other way round: remove the LimitRange and quota (`kubectl delete limitrange per-truck -n atithi; kubectl delete quota wing-budget -n atithi`), then create a quota on CPU and memory and try a pod with no `resources`:

```bash
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: ResourceQuota
metadata: {name: cpu-budget, namespace: atithi}
spec: {hard: {requests.cpu: "2", limits.cpu: "4", requests.memory: 2Gi, limits.memory: 4Gi}}
EOF
kubectl run bare -n atithi --image=busybox:1.36 -- sleep 600
kubectl delete quota cpu-budget -n atithi
```

Expected: `Error from server (Forbidden): pods "bare" is forbidden: failed quota: cpu-budget: must specify limits.cpu for: bare; limits.memory for: bare; requests.cpu for: bare; requests.memory for: bare`. With a CPU and memory quota, every pod must declare requests and limits (or get them from a LimitRange).

### B6. Probes

A readiness probe that never passes:

```bash
kubectl patch deployment rooms-service -n atithi --type json \
  -p '[{"op":"replace","path":"/spec/template/spec/containers/0/readinessProbe/httpGet/path","value":"/nope"}]'
sleep 20
kubectl get pods -n atithi -l app=rooms
kubectl get deploy rooms-service -n atithi
kubectl get endpointslices -n atithi -l kubernetes.io/service-name=rooms-service \
  -o jsonpath='{range .items[*].endpoints[*]}{.addresses[0]} ready={.conditions.ready}{"\n"}{end}'
kubectl rollout undo deployment/rooms-service -n atithi
```

What we saw: the new pod sat at `0/1 Running`, the two old pods stayed `1/1`, the Deployment said `READY 2/2, UP-TO-DATE 1, AVAILABLE 2`, and the endpoint list had two `ready=true` and one `ready=false`. The rollout did not take down the working pods: that is the "readiness protects rolling updates" claim, observed. `rollout undo` printed a warning that rolling back does not update the `last-applied-configuration` annotation of an object managed with `kubectl apply`. It worked, but re-apply your YAML afterwards.

A liveness probe that never passes (we patched path `/nope` and a 3 second period, waited 25 seconds): both pods showed `RESTARTS 2` and one flipped to `0/1`. Same undo afterwards.

### B6b. A helper in the same pod: the sidecar

A **sidecar** is a second container in the same pod that helps the main one: shipping logs, refreshing certificates, proxying traffic. The two share the pod's network and can share a volume. Save as `sidecar.yaml`:

```yaml
apiVersion: v1
kind: Pod
metadata: {name: sidecar-classic}
spec:
  containers:
  - name: app
    image: busybox:1.36
    command: ["/bin/sh","-c","i=0; while true; do echo \"$(date +%T) booking $i\" >> /var/log/app/app.log; i=$((i+1)); sleep 2; done"]
    volumeMounts: [{name: logs, mountPath: /var/log/app}]
  - name: log-shipper
    image: busybox:1.36
    command: ["/bin/sh","-c","tail -n+1 -F /var/log/app/app.log"]
    volumeMounts: [{name: logs, mountPath: /var/log/app}]
  volumes: [{name: logs, emptyDir: {}}]
```

```bash
kubectl apply -f sidecar.yaml
kubectl logs sidecar-classic -c app           # empty: the app writes to a file, not to stdout
kubectl logs sidecar-classic -c log-shipper   # the lines, read from the shared volume
```

Expected (ours): the first command prints nothing and the second prints `... booking 0`, `... booking 1`, and so on. The shipper reads what the app wrote, through the shared `emptyDir`. `READY` shows `2/2`.

**Native sidecar (Kubernetes 1.29 and later, on by default in the 1.37 we used).** Put the helper under `initContainers` with `restartPolicy: Always`:

```yaml
spec:
  initContainers:
  - name: log-shipper
    image: busybox:1.36
    restartPolicy: Always          # this one line makes it a native sidecar
    command: ["/bin/sh","-c","touch /var/log/app/app.log; tail -n+1 -F /var/log/app/app.log"]
    volumeMounts: [{name: logs, mountPath: /var/log/app}]
  containers:
  - name: app
    # the same app container as above
```

It works the same way and is listed under `initContainerStatuses` in `kubectl get pod -o yaml`. It starts **before** the app and stops **after** it. That matters most in a **Job**. With a classic sidecar, our Job stayed `Running 0/1` and its pod stayed `1/2 NotReady` for 45 seconds after the work container had finished, because the helper never exits. With a native sidecar the same Job showed `Complete 1/1`. Clean up: `kubectl delete pod sidecar-classic` (and any Job you made).

### B7. A service calls a service, and fails fast

```bash
kubectl apply -f lab_files/k8s/60-rbac.yaml
kubectl apply -f lab_files/k8s/11-bookings.yaml -f lab_files/k8s/12-web.yaml
kubectl rollout status deployment/bookings-service -n atithi
kubectl exec -n atithi tester -- wget -qO- http://bookings-service:5000/api/bookings/
```

Expected (ours): `{"mode":"holiday","per_page":"20","rooms":{"mode":"holiday","per_page":"20","service":"rooms"},"service":"bookings"}`. The booking answer contains the rooms answer: `bookings` called `http://rooms-service:5000/api/rooms/` by DNS name.

Now take `rooms` away:

```bash
kubectl scale deployment rooms-service -n atithi --replicas=0
sleep 4
kubectl exec -n atithi tester -- sh -c 'time wget -qO- -T10 http://bookings-service:5000/api/bookings/'
kubectl scale deployment rooms-service -n atithi --replicas=2
```

Expected (ours): `wget: server returned error: HTTP/1.1 503 SERVICE UNAVAILABLE` after **0.6 seconds**. A Service with no pods behind it refuses at once, and the app's two short retries (0.2 s and 0.4 s of waiting) add up to 0.6 s. The caller got a clean, small error and not a hang. In Part D you will see the harsher case: a blocked path does not refuse, it silently times out.

**Check yourself:**

- [ ] You saw an environment variable stay old after a ConfigMap change, and a restart fix it.
- [ ] You can name the error that shows a quota being hit, and where it appears.
- [ ] You saw an old pod keep serving while a new pod failed its readiness probe.

---

## Part C: persistent storage (Episode 3)

**Goal:** make storage three ways and meet every trap in the script. (Object names such as `locker-1`, `locker-claim`, `per-truck` and `wing-budget` are the tested names from the first version of the story; they are kept as they are.)

### C1. Dynamic provisioning: Postgres with a claim

```bash
kubectl get storageclass
kubectl apply -f lab_files/k8s/13-postgres.yaml
kubectl rollout status deployment/postgres -n atithi
kubectl get pv,pvc -n atithi
```

Expected (ours): one StorageClass, `standard (default)`, provisioner `rancher.io/local-path`, reclaim `Delete`, binding `WaitForFirstConsumer`, expansion not allowed. After the Postgres pod starts, a `postgres-data` claim shows `Bound` to a volume named `pvc-<uuid>` of `1Gi`, class `standard`. Nobody created that volume by hand. In kind a claim stays `Pending` until a pod uses it (`WaitForFirstConsumer`), then the volume appears.

Put some data in, delete the pod, and check:

```bash
until kubectl exec -n atithi deploy/postgres -- pg_isready -h 127.0.0.1 -U postgres >/dev/null 2>&1; do sleep 2; done
kubectl exec -n atithi deploy/postgres -- psql -U postgres -tA -c 'create table if not exists bookings(id serial, guest text); insert into bookings(guest) values ($$asha$$),($$ravi$$); select count(*) from bookings;'
kubectl delete pod -n atithi -l app=postgres
kubectl rollout status deployment/postgres -n atithi
until kubectl exec -n atithi deploy/postgres -- pg_isready -h 127.0.0.1 -U postgres >/dev/null 2>&1; do sleep 2; done
kubectl exec -n atithi deploy/postgres -- psql -U postgres -tA -c 'select count(*) from bookings;'
```

Expected: `2`, then after the new pod starts, `2` again. (We use `-h 127.0.0.1` for the readiness check for the reason in the Session 21 guide.) The records survived the pod.

### C2. Two things a claim will refuse

```bash
kubectl patch pvc postgres-data -n atithi -p '{"spec":{"resources":{"requests":{"storage":"2Gi"}}}}'
kubectl patch pvc postgres-data -n atithi -p '{"spec":{"accessModes":["ReadWriteMany"]}}'
```

Expected (ours): the first says `Forbidden: only dynamically provisioned pvc can be resized and the storageclass that provisions the pvc must support resize`. kind's default class does not allow expansion, so on this cluster you cannot see a resize succeed (the script's `allowVolumeExpansion` rule, confirmed by its absence). The second says `spec is immutable after creation except resources.requests and volumeAttributesClassName for bound claims`.

### C3. A manual PV, and the default-class trap

The script's lab makes a PV (`hostPath`) and a PVC and expects them to bind. **They do not, if you leave out `storageClassName`.** We tried it:

```bash
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: PersistentVolume
metadata: {name: locker-0}
spec:
  capacity: {storage: 1Gi}
  accessModes: [ReadWriteOnce]
  persistentVolumeReclaimPolicy: Retain
  hostPath: {path: /tmp/data}
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata: {name: claim-0, namespace: atithi}
spec:
  accessModes: [ReadWriteOnce]
  resources: {requests: {storage: 500Mi}}
EOF
sleep 3
kubectl get pvc claim-0 -n atithi -o jsonpath='class={.spec.storageClassName} status={.status.phase}{"\n"}'
kubectl get pv locker-0
```

Expected (ours): `class=standard status=Pending`, and `locker-0 ... Retain Available`. The claim picked up the cluster's default class, so it looked for a `standard` volume (and waited for a pod), and ignored our class-less volume. Clean up: `kubectl delete pvc claim-0 -n atithi; kubectl delete pv locker-0`.

The fix is to give both a class name (`manual`, which does not need to exist as a StorageClass). `lab_files/k8s/30-pv-pvc-pod.yaml` does that:

```bash
kubectl apply -f lab_files/k8s/30-pv-pvc-pod.yaml
kubectl wait -n atithi --for=condition=Ready pod/locker-user --timeout=90s
kubectl get pv,pvc -n atithi | grep locker
kubectl exec -n atithi locker-user -- sh -c 'echo hi > /data/a; cat /data/a'
```

Expected (ours): `persistentvolume/locker-1 1Gi RWO Retain Bound atithi/locker-claim` and `persistentvolumeclaim/locker-claim Bound locker-1 1Gi RWO manual`, then `hi`. The claim asked for `500Mi` and shows `1Gi`: it got the whole volume.

Delete the pod and make another with the same claim (apply the file again, it recreates the pod and leaves the PV and PVC alone):

```bash
kubectl delete pod locker-user -n atithi
kubectl apply -f lab_files/k8s/30-pv-pvc-pod.yaml
kubectl wait -n atithi --for=condition=Ready pod/locker-user --timeout=90s
kubectl exec -n atithi locker-user -- cat /data/a
```

Expected: `hi`. The data outlived the pod.

### C4. Deleting the claim

```bash
kubectl delete pvc locker-claim -n atithi --wait=false
sleep 3
kubectl get pvc locker-claim -n atithi
kubectl delete pod locker-user -n atithi
sleep 4
kubectl get pvc locker-claim -n atithi
kubectl get pv locker-1
```

What we saw: while the pod used it, the claim sat in **`Terminating`**. After the pod was gone, the claim was gone, and the volume read `locker-1 ... Retain Released atithi/locker-claim manual`. The file was still on the node's disk (we read `hi` from `/tmp/data/a` inside the kind worker). Then we applied the file again to make a **new** claim for the same volume: it stayed **`Pending`** and the volume stayed `Released`. A released volume is not handed to a new claim by itself: someone has to clean it up on purpose.

### C5. Size and mode must match

With a fresh `manual` volume (`1Gi`, `ReadWriteOnce`), we made one claim asking for `ReadWriteMany` and another asking for `2Gi`. Both stayed `Pending` (the volume stayed `Available`). The event on the claim also said `storageclass.storage.k8s.io "manual" not found`: that is only noise from the cluster trying to provision for a class name that has no provisioner. Clean up all test volumes and claims before moving on: `kubectl delete pvc --all -n atithi` would also delete Postgres' claim, so delete by name and check with `kubectl get pv,pvc -A`.

### C6. Optional: Jenkins on Kubernetes, with a volume (tested on `kind`)

The trainers' demo runs Jenkins with `kubectl run jenkins --image=jenkins/jenkins:lts`. That works for a demo and fails for real use. We tested three designs on a local `kind` cluster (one control plane, one worker, Kubernetes v1.37.0, `kind` v0.33.0, `jenkins/jenkins:lts` for arm64). Files are in `_lab_tools/k8s-extras/jenkins/`.

**Getting the image in.** The image is large (the arm64 export was 246 MB). Pulling it inside the node was very slow for us (after 12 minutes only about 49 MB had arrived). `kind load docker-image` failed on our Docker 29 with `ctr: content digest sha256:...: not found`. This worked, for each node:

```bash
docker save --platform linux/arm64 -o jenkins.tar jenkins/jenkins:lts
docker exec -i --privileged lab-worker ctr --namespace=k8s.io images import --digests --snapshotter=overlayfs - < jenkins.tar
```

Then use `imagePullPolicy: IfNotPresent` so the node uses the copy it has.

**Design 1: a bare pod (the demo).**

```bash
kubectl run jenkins --image=jenkins/jenkins:lts --image-pull-policy=IfNotPresent
kubectl exec jenkins -- sh -c 'ls /var/jenkins_home/secrets/initialAdminPassword; id -u'
kubectl get pod jenkins -o jsonpath='{.metadata.ownerReferences}'
kubectl delete pod jenkins; kubectl get pods
```

What we saw: the pod was `Running` and the file `initialAdminPassword` existed (33 bytes; Jenkins runs as user `1000`). `ownerReferences` was **empty**: no controller owns the pod. After `delete pod`, `kubectl get pods` said `No resources found`. **A deleted bare pod does not come back.** (Do not print the password into a shared screen or chat; read it with `kubectl exec` only when you log in.)

**Design 2: a Deployment, no volume.** `j1-deployment-no-volume.yaml`. We wrote `marker.txt` into `/var/jenkins_home`, deleted the pod, and the Deployment made a new one within seconds. `cat marker.txt` then failed with exit code `1`. **The pod came back, the data did not**: jobs, plugins and the admin password are all in `/var/jenkins_home`.

**Design 3: a Deployment with a claim.** Save as `jenkins-pvc.yaml`:

```yaml
# Jenkins as a Deployment with a PVC for /var/jenkins_home.
# Strategy Recreate: a ReadWriteOnce volume cannot be used by an old and a new pod at once.
apiVersion: v1
kind: PersistentVolumeClaim
metadata: {name: jenkins-home}
spec:
  accessModes: [ReadWriteOnce]
  resources: {requests: {storage: 2Gi}}
---
apiVersion: apps/v1
kind: Deployment
metadata: {name: jenkins}
spec:
  replicas: 1
  strategy: {type: Recreate}
  selector: {matchLabels: {app: jenkins}}
  template:
    metadata: {labels: {app: jenkins}}
    spec:
      securityContext: {fsGroup: 1000}      # Jenkins runs as user 1000; fsGroup makes a fresh volume writable by it
      containers:
      - name: jenkins
        image: jenkins/jenkins:lts
        imagePullPolicy: IfNotPresent
        ports: [{containerPort: 8080}, {containerPort: 50000}]
        resources:
          requests: {memory: 512Mi, cpu: 250m}
          limits: {memory: 1Gi}
        volumeMounts: [{name: home, mountPath: /var/jenkins_home}]
        readinessProbe:
          httpGet: {path: /login, port: 8080}
          initialDelaySeconds: 20
          periodSeconds: 5
      volumes:
      - name: home
        persistentVolumeClaim: {claimName: jenkins-home}
---
apiVersion: v1
kind: Service
metadata: {name: jenkins}
spec:
  type: ClusterIP
  selector: {app: jenkins}
  ports:
  - {name: web, port: 8080, targetPort: 8080}
  - {name: agent, port: 50000, targetPort: 50000}
```

```bash
kubectl apply -f jenkins-pvc.yaml
kubectl rollout status deploy/jenkins
kubectl exec deploy/jenkins -- sh -c 'echo job-data > /var/jenkins_home/marker.txt'
kubectl delete pod -l app=jenkins
kubectl rollout status deploy/jenkins
kubectl exec deploy/jenkins -- cat /var/jenkins_home/marker.txt
```

What we saw: the claim was `Bound` (`2Gi`, `RWO`, class `standard`, provisioner `rancher.io/local-path`). The pod was ready after about 21 seconds (the probe waits 20 s first). After deleting the pod the new one printed `job-data`, and the checksum of `initialAdminPassword` was **the same** before and after. We checked this twice, the second time from a clean start with the file above. **The data survives the pod.**

Four things we saw that matter:

1. **The volume ties the pod to a node.** The PV had `nodeAffinity` for `lab34j-worker`. With a local disk, if that node is drained or lost, the pod cannot start elsewhere (we read the affinity, we did not test a second worker). Cloud disks (Session 24) behave differently, and we did not test them.
2. **`strategy: Recreate` matters.** With the default `RollingUpdate`, a change (`kubectl set env deploy/jenkins X=1`) started the new pod while the old one was still `1/1 Running`, for about 20 seconds, both using the same home folder (on `kind` there is one worker, so both could mount it). Two Jenkins on one home is a corruption risk. `Recreate` stops the old pod first. The cost is a short gap with no Jenkins.
3. **Memory is a real limit.** Jenkins used about 570 MB just after it started, and about 330 MB later. With `limits.memory: 256Mi` it ran, sitting at the limit (268,173,312 of 268,435,456 bytes) without being killed in our 45 seconds. With `128Mi` it was `OOMKilled` (exit `137`, 3 restarts in 75 seconds). The data survived the crash loop. The file above asks for `512Mi` and limits to `1Gi`.
4. **A `LoadBalancer` Service stays `<pending>` on `kind`** (`EXTERNAL-IP <pending>` after 10 seconds). There is no cloud to give it an address. Use `kubectl port-forward svc/jenkins 8080:8080`. Without the unlock step, `/` answers `403` and `/login` answers `200`.

Clean up: `kubectl delete -f jenkins-pvc.yaml` (the claim goes too, and so does the data) and `kind delete cluster`.

### C6b. The same Jenkins on GKE Standard (tested 2026-11-30)

The same `j2-deployment-pvc.yaml` on a zonal GKE Standard cluster (2 nodes, Kubernetes 1.36.4). Nothing in the file changed.

- The 2Gi claim became a real **2 GB `pd-balanced` disk** in the cluster's zone (storage class `standard-rwo`, a default on GKE). Jenkins was `Ready` **52 seconds** after `kubectl apply`. The mount folder showed owner `root` and mode `2775` (group-writable because of `fsGroup: 1000`), and Jenkins wrote to it.
- **Pod deleted:** back and ready in **66 seconds** with the marker file and the `initialAdminPassword` checksum unchanged.
- **Pod moved to the other node** (`kubectl cordon` the node, then delete the pod): ready in **31 seconds** on the other node. The events showed a `Waiting for detach` warning for about 20 seconds and then `AttachVolume.Attach succeeded`. Data unchanged. This works because both nodes are in the same zone; a zonal disk cannot follow a pod to another zone.
- **Real `LoadBalancer`:** patching the Service to `type: LoadBalancer` gave an external IP in **41 seconds**; `/login` answered `200` and `/` answered `403`, as on kind. We set `loadBalancerSourceRanges` to our own address; a pod without that address could not connect. Jenkins used about **258 MB** of memory after start.
- **During a node-pool upgrade** (see Session 24, Part E) the pod had to move twice and Jenkins was unreachable twice for about **55 seconds each**. The data and the load balancer address stayed the same. That is the cost of one replica with `strategy: Recreate`.

**Not tested:** the official Jenkins Helm chart, the Kubernetes plugin that starts a pod per build, a StatefulSet version, backups of `/var/jenkins_home`, and Jenkins and plugin upgrades.

**Check yourself:**

- [ ] You saw a PV appear on its own after a claim was used by a pod.
- [ ] You saw the manual claim stay `Pending` without a class, and `Bound` with one.
- [ ] You can say what `Released` means, and why the new claim stayed `Pending`.

---

## Part D: Ingress, network policy, RBAC and Helm (Episode 4)

**Goal:** one entry point, a default-deny namespace, a limited ServiceAccount and a packaged release.

### D1. The Ingress

The script warns that `ingress-nginx` is retired, so we used Traefik, installed with Helm:

```bash
helm repo add traefik https://traefik.github.io/charts
helm repo update
helm install traefik traefik/traefik -n traefik --create-namespace --wait --timeout 180s
kubectl get pods -n traefik
kubectl get ingressclass
```

Expected (ours, took about 20 seconds): chart `traefik-42.4.1`, Traefik `v3.7.19`, one pod `1/1 Running`, and the class `traefik (default)`. The Traefik Service is a `LoadBalancer` with `EXTERNAL-IP <pending>`: on kind nothing hands out a public address, so we reach it with a port-forward.

```bash
kubectl apply -f lab_files/k8s/40-ingress.yaml
kubectl port-forward -n traefik svc/traefik 8081:80
```

In a second terminal:

```bash
curl -s localhost:8081/ | head -c 100
curl -s localhost:8081/api/rooms/
curl -s localhost:8081/api/bookings/
curl -s -o /dev/null -w '%{http_code}\n' localhost:8081/api/nothing
```

Expected (ours): the nginx welcome page for `/`; `{"mode":"holiday","per_page":"20","service":"rooms"}`; the bookings JSON containing the rooms JSON; and `404`, which is nginx's own 404 page: the unknown path matched the `/` rule, so it went to `web`.

### D2. The path trap, and its fix

The ingress sends the path to the service **unchanged**. We deployed the plain `rooms:slim` image (Session 22), which only knows `/health`, behind the path `/plain` (`kind load docker-image rooms:slim --name lab25` first, and `imagePullPolicy: IfNotPresent`):

```bash
curl -s -o /dev/null -w '%{http_code}\n' localhost:8081/plain/health
```

Expected (ours): **`404`**. The app received `/plain/health`, which it does not have. Now strip the prefix with a Traefik middleware:

```yaml
apiVersion: traefik.io/v1alpha1
kind: Middleware
metadata: {name: strip-plain, namespace: atithi}
spec:
  stripPrefix: {prefixes: [/plain]}
```

and add the annotation `traefik.ingress.kubernetes.io/router.middlewares: atithi-strip-plain@kubernetescrd` to the Ingress. Then `curl localhost:8081/plain/health` printed **`ok` with 200**. (That annotation is Traefik's own. A different controller has its own way, and Gateway API has another.) The lab image `atithi-demo` avoids the problem by serving its routes under `/api/<service>/`.

### D3. A default-deny namespace

First, what is reachable with no policy:

```bash
kubectl exec -n atithi deploy/web -- sh -c 'nc -zv -w3 postgres 5432'
kubectl exec -n atithi tester -- sh -c 'nc -zv -w3 rooms-service 5000'
```

Expected (ours): both say `open`. Now default-deny only:

```bash
kubectl apply -f - <<'EOF'
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata: {name: default-deny-ingress, namespace: atithi}
spec: {podSelector: {}, policyTypes: [Ingress]}
EOF
sleep 4
kubectl exec -n atithi deploy/web -- sh -c 'nc -zv -w3 postgres 5432'
kubectl exec -n atithi tester -- sh -c 'nc -zv -w3 rooms-service 5000'
curl -s -m6 -o /dev/null -w '%{http_code}\n' localhost:8081/api/rooms/
```

What we saw: `Operation timed out` and `Connection timed out`, and the Ingress call returned `000` (curl gave up). **kind's network plugin (kindnet) did enforce the policy** on our version, which the script's handout says to check. Two lessons: a blocked path does not say "refused", it hangs; and the closed namespace also closed the **front door**: Traefik lives in another namespace, so default-deny cut it off too.

The service call under default-deny: we ran the bookings call to `rooms-service` from inside the `bookings` pod with a 3 second timeout. It failed after **4 seconds** with `URLError <urlopen error timed out>`. Through the Ingress, `/api/bookings/` gave `000` after the 12 seconds we allowed. This is the timeout lesson of Episode 2, live: a timeout in the code is what turns a hang into an answer.

Now apply the real set, `lab_files/k8s/50-netpol.yaml`. It has five policies: default-deny, allow the Ingress controller's namespace to `web`/`rooms`/`bookings`, `web` and `bookings` to `rooms` on 5000, `web` to `bookings` on 5000, and only `bookings` to `postgres` on 5432.

```bash
kubectl apply -f lab_files/k8s/50-netpol.yaml
sleep 5
kubectl exec -n atithi deploy/web -- sh -c 'nc -zv -w3 rooms-service 5000'
kubectl exec -n atithi deploy/web -- sh -c 'nc -zv -w3 bookings-service 5000'
kubectl exec -n atithi deploy/web -- sh -c 'nc -zv -w3 postgres 5432'
kubectl exec -n atithi tester -- sh -c 'nc -zv -w3 rooms-service 5000'
kubectl exec -n atithi deploy/bookings-service -- python -c "import socket; socket.create_connection(('postgres',5432),3); print('open')"
for p in / /api/rooms/ /api/bookings/; do curl -s -m6 -o /dev/null -w "$p %{http_code}\n" localhost:8081$p; done
```

Expected (ours): `web -> rooms` open, `web -> bookings` open, **`web -> postgres` timed out**, the unlabelled `tester -> rooms` timed out, `bookings -> postgres` open, and all three Ingress paths `200`. Only the paths we named exist. (We did not add egress rules, so DNS needed no special rule. If you add egress deny, open DNS.)

### D4. A limited ServiceAccount

```bash
SA=system:serviceaccount:atithi:bookings-sa
kubectl auth can-i list secrets --as=$SA -n atithi
kubectl auth can-i get configmaps --as=$SA -n atithi
kubectl auth can-i delete pods --as=$SA -n atithi
kubectl auth can-i get configmaps --as=$SA -n default
kubectl auth can-i list secrets -n atithi
```

Expected (ours): `no`, `yes`, `no`, `no`, `yes` (the last one is you, the cluster admin). The service account can read ConfigMaps in its own namespace and nothing else, not even the same thing in another namespace. We did **not** test the `securityContext` hardening the script mentions (non-root, read-only filesystem) on these pods.

### D5. The Helm chart

```bash
helm lint lab_files/chart/atithi
helm template atithi lab_files/chart/atithi | grep -E '^kind|replicas'
helm install atithi lab_files/chart/atithi -n helmtest --create-namespace --wait --timeout 120s
kubectl get deploy -n helmtest
helm upgrade atithi lab_files/chart/atithi -n helmtest -f lab_files/chart/atithi/values-prod.yaml --wait --timeout 120s
kubectl get deploy -n helmtest
helm history atithi -n helmtest
helm rollback atithi 1 -n helmtest --wait --timeout 120s
kubectl get deploy -n helmtest
helm uninstall atithi -n helmtest
kubectl delete ns helmtest
```

What we saw: `helm lint` passed (only an "icon is recommended" note). Install: `STATUS: deployed`, `REVISION: 1`, with `bookings-service 1/1` and `rooms-service 2/2`. Upgrade with the prod values: `REVISION: 2`, `bookings 2/2` and `rooms 3/3`. `helm history` listed revision 1 `superseded` and revision 2 `deployed`. Rollback printed `Rollback was a success!`, the counts went back to `1/1` and `2/2`, and history then showed **three** revisions: a rollback is a new revision, not a rewind. (This is Helm 4. We did not test Helm 3.)

### D6. The search order

We exercised most rows of the script's table during this guide: `Pending` (quota and claims, B5, C3, C5), `CrashLoopBackOff` and `ImagePullBackOff` (Sessions 23 and 24), empty endpoints (Session 23), `ingress 404` (D2), `PVC Pending` (C3, C5). Practise the table by breaking things one at a time and answering with `kubectl describe` and `kubectl get events --sort-by=.lastTimestamp` before you change anything.

**Check yourself:**

- [ ] All three Ingress paths answer 200.
- [ ] You saw default-deny block the Ingress too, and fixed it with the allow policy.
- [ ] You can show with `can-i` that the service account cannot list secrets.
- [ ] You rolled back a Helm release and saw the revision number go up.

---

### Handover note for ATITHI-025

```
Ticket:        ATITHI-025 Atithi services on Kubernetes
Built:         namespace with web, rooms, bookings, Postgres (PVC), limits and quota, Ingress with three paths, default-deny network policy + allow list, least-privilege ServiceAccount
Reach it:      one Ingress address (path /, /api/rooms, /api/bookings); services talk by name inside the cluster
Data:          Postgres on a persistent disk (survives a pod delete); the disk can grow (restart the pod after), not shrink
Cost running:  on a cloud cluster: nodes + disks + load balancer; read the current prices; local kind is free
Undo:          delete the namespace (this removes the claims and, on GKE, the disks), delete the Ingress first so the load balancer goes, then check Disks and Load balancing pages
Known gaps:    one Postgres, no replica, no backup (Session 13 covers managed databases); no TLS yet; no monitoring yet (Session 26)
Next ticket:   ATITHI-026 tell me before the guest notices (Session 26)
```

## Clean up

```bash
pkill -f 'port-forward -n traefik'
kind delete cluster --name lab25
docker rmi atithi-demo:1.0
docker images | grep -E 'rooms|atithi'
```

Expected from the delete: `Deleted nodes: [...]` with three names. Deleting the cluster removes the volumes, the claims and the files under `/tmp/data` inside the node containers.

## If something goes wrong

| Symptom | Likely cause | Fix |
|---|---|---|
| `kind load ... ctr: content digest ... not found` | Multi-platform image pulled from a registry (Docker's containerd image store) | Do not load it; let the nodes pull it, or load only images you built |
| `exec: "wget": executable file not found` in an app pod | The slim image has no `wget` | Use the `tester` pod, or `python -c` |
| Env var still old after a ConfigMap change | Env is read at start | `kubectl rollout restart`, then check pods by name |
| `FailedCreate ... exceeded quota` on the ReplicaSet | The namespace's budget is full | Scale down, or raise the quota |
| Manual PVC stays `Pending`, PV `Available` | No `storageClassName`, so the default class was used | Same class name on both |
| New claim for a `Released` volume stays `Pending` | Released volumes are not reused automatically | Clean up and re-create the volume on purpose |
| Ingress works, then everything times out after default-deny | The Ingress controller's namespace is blocked too | Allow it (policy 2 in `50-netpol.yaml`) |
| 404 from the app behind an Ingress path | The prefix is passed on unchanged | Strip it (D2) or serve the prefix |
| `pg_isready` passes but `psql` is refused on a new volume | Postgres' temporary start-up server | `-h 127.0.0.1` (Session 21 guide) |

## Real GKE Autopilot results (2026-11-24, asia-south1, cluster and disks deleted the same day)

Same manifests, with the image pushed to Artifact Registry (`docker buildx build --platform linux/amd64 ... --push`) and `roles/artifactregistry.reader` granted to the nodes' service account. **Apply `60-rbac.yaml` before `11-bookings.yaml`:** the bookings Deployment needs the `bookings-sa` ServiceAccount, and without it no pod is created (`error looking up service account`, 0 pods, no obvious error in `kubectl get pods`).

| Topic | Result on GKE |
|---|---|
| Default class | `standard-rwo (default)`, provisioner `pd.csi.storage.gke.io`, `WaitForFirstConsumer`, **expansion allowed** |
| Dynamic provisioning | `postgres-data` (1Gi) bound and Postgres ready in about **26 s**; a real `pd-balanced` Persistent Disk appeared in `gcloud compute disks list` |
| Data survives a pod delete | `2` rows before and after |
| **PVC resize (works here)** | patched `1Gi` to `3Gi`: the cloud disk became 3 GB at once, the PVC showed `FileSystemResizePending` ("waiting for user to (re-)start a pod"); after the pod restarted, `df` showed `3.0G` and the rows were intact |
| Shrink | refused: `field can not be less than status.capacity` |
| StatefulSet (`pg`, 2 replicas, `volumeClaimTemplates`) | `pg-0` then `pg-1`, each with its own disk `data-pg-N`; deleting `pg-0` brought back `pg-0` with its own data; **scaling to 1 left `data-pg-1` in place** (clean it up by hand) |
| CPU limit `250m` | `cpu.max 25000 100000`; the busy loop used `251m`; about half of all periods were throttled (`nr_throttled 407 of 806`). Throttling slows the pod, it does not kill it (unlike the memory limit). |
| `securityContext` (`runAsNonRoot`, `readOnlyRootFilesystem`, drop `ALL`, `allowPrivilegeEscalation: false`) | `uid=10001`; writing `/x` gave `Read-only file system`; writing to the `emptyDir` at `/tmp` worked |
| Deleting the namespace | removed the PVs and all four Persistent Disks; no disks or load-balancer parts were left |

**GKE built-in Ingress (Ingress on a managed cluster).**

- **Do not write `ingressClassName: gce`.** GKE has no IngressClass object (`kubectl get ingressclass` is empty), so the Ingress is silently ignored (no address, no events). Use the annotation `kubernetes.io/ingress.class: gce` (or leave the class out).
- Services need no change (Autopilot uses container-native load balancing; the Service gets a `cloud.google.com/neg` annotation by itself).
- It took about **2.5 minutes** from `Address` appearing to the first 200 (`000`, then Google's 404 page, then 200).
- **Health-check trap (real):** the load balancer's health check path is taken from a pod's **readiness probe at the time the Ingress is created**. Our `bookings` pod did not exist yet (missing ServiceAccount), so the check fell back to `/`, which returns 404, and `/api/bookings/` answered **502** while `/` and `/api/rooms/` were 200. Fix with a `BackendConfig` (`healthCheck: {type: HTTP, requestPath: /health, port: 5000}`) and the Service annotation `cloud.google.com/backend-config: '{"default":"bookings-hc"}'`; it took about 2 minutes to turn healthy. Check with `gcloud compute backend-services get-health NAME --global`.
- Deleting the Ingress took longer than two minutes because the controller removes the load balancer first.


## What we did not test

- **TLS on the Ingress** (managed certificates), **Gateway API**, and **egress** NetworkPolicies (the GKE run covered the Ingress, disks, resize, StatefulSet, `securityContext` and CPU throttling).
- **EKS** and its disks.
- **`ingress-nginx`.** We followed the script and used Traefik. We did not check the retirement date given in the script.
- **Metrics-based scaling (HPA),** which belongs to a later session.
- **Helm 3.** Everything used Helm 4.3.2.
