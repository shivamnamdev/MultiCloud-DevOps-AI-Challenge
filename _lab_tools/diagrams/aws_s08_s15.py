import sys; sys.path.insert(0, "_lab_tools/diagrams")
from kit import Diagram
from captions_hi import HI
B = "social-content/course-product/"
def flow(d, y, items, x0=24, w=160, h=64, gap=28):
    xs = []
    for i, (t, s, c) in enumerate(items):
        x = x0 + i * (w + gap); xs.append(x); d.card(x, y, w, h, t, s, c)
    for i in range(len(items) - 1):
        d.arrow([(xs[i] + w, y + h/2), (xs[i+1], y + h/2)], "")
    return xs
def story_key(d, y, lines):
    """Separate key strip: story words -> real names, never mixed into the cards (version 2 story, 2026-12-03)."""
    d.zone(24, y, 1052, 30 + 24 * len(lines), "In the story (Atithi Hotels, version 2): story word -> real name", "orange", dashed=True)
    for k, t in enumerate(lines):
        d.note(44, y + 42 + 24 * k, t)
REAL = "Run on real AWS in ap-south-1 and deleted the same day; numbers are from that run."

# ---------- S08
d = Diagram(1100, 740, "Launch one EC2 instance, and read its error messages (Session 8)",
            "Key pair, security group, launch with user data, then log in. When it fails, the message tells you which layer.")
flow(d, 90, [("Key pair", "private key, chmod 400", "gray"), ("Security group", "22 from your IP, 80 open", "orange"),
             ("Launch", "user data, tags, IMDSv2", "blue"), ("nginx up", "about 36 s after running", "green"), ("SSH in", "right key, right user", "purple")], w=170, gap=45)
d.zone(24, 200, 520, 340, "Read the error", "red")
d.card(50, 240, 470, 70, "Connection timed out", "no answer: security group, wrong IP, no public IP", "red")
d.card(50, 330, 470, 70, "Connection refused", "reached the instance, nothing listening (sshd stopped)", "orange")
d.card(50, 420, 470, 70, "Permission denied", "wrong key or wrong user (ubuntu or ec2-user)", "purple")
d.zone(576, 200, 500, 340, "Lifecycle and cleanup", "blue")
d.card(600, 240, 220, 64, "Stop, then start", "a new public IP", "blue")
d.card(850, 240, 200, 64, "Elastic IP", "stays the same; bills if idle", "orange")
d.card(600, 330, 220, 64, "IMDSv2", "no token: 401. With token: ok", "green")
d.card(850, 330, 200, 64, "Terminate", "root volume goes with it", "gray")
d.card(600, 420, 450, 70, "Leftovers check", "volumes, Elastic IPs, snapshots, in every Region you used", "red")
d.note(24, 560, "Port 8080, which the group does not allow, just hangs (curl exit 28). A stopped nginx on port 80 is refused (exit 7).")
story_key(d, 590, ["landlord -> AWS   ·   owner who signed, second lock -> root user, MFA   ·   city, campus -> Region, Availability Zone   ·   booked hall -> EC2 instance",
                   "set-up hall to photocopy -> AMI   ·   hall size and purpose -> instance type   ·   door key -> key pair   ·   door guard -> security group",
                   "slip at the first opening -> user data   ·   info board inside the hall -> instance metadata (IMDSv2)   ·   closed for now / released -> stop / terminate"])
d.note(24, 722, REAL + " Console steps were not clicked through.", "#8a94a3")
d.save(B + "SESSION-08_aws-ec2-basics/diagrams/first-ec2-instance.svg")

# ---------- S09
d = Diagram(1100, 740, "IAM: users, policies and roles (Session 9)",
            "Permissions come from policies. A role gives temporary credentials. Long-lived keys are the risk.")
d.zone(24, 80, 330, 400, "Users, groups, policies", "blue")
d.card(50, 120, 280, 60, "Group atithi-developers", "a set of users", "purple")
d.card(50, 210, 280, 60, "User atithi-asha", "a member", "blue")
d.card(50, 300, 280, 60, "Policy: a JSON document", "Allow ... Deny ...", "orange")
d.arrow([(190, 210), (190, 180)], ""); d.arrow([(190, 300), (190, 270)], "")
d.note(50, 400, "Answers from the simulator:")
d.note(50, 424, "allowed, implicitDeny, explicitDeny.")
d.note(50, 448, "An explicit Deny beats any Allow.")
d.zone(385, 80, 330, 400, "A role and its trust", "purple")
d.card(410, 120, 280, 60, "Role", "an identity you assume, not a person", "purple")
d.card(410, 210, 280, 70, "Trust policy", "who may assume it. EC2 only: a user is refused", "red")
d.card(410, 310, 280, 70, "assume-role (STS)", "temporary keys, ASIA..., 1 hour", "green")
d.arrow([(550, 180), (550, 210)], ""); d.arrow([(550, 280), (550, 310)], "")
d.zone(746, 80, 330, 400, "An EC2 instance with no stored key", "green")
d.card(770, 120, 280, 60, "Instance profile", "carries the role", "green")
d.card(770, 210, 280, 70, "Metadata service", "hands out keys that rotate (about 6 hours)", "blue")
d.card(770, 310, 280, 70, "aws s3 ls works", "no ~/.aws folder, no stored key", "green")
d.arrow([(910, 180), (910, 210)], ""); d.arrow([(910, 280), (910, 310)], "")
d.card(24, 500, 520, 70, "Key drill", "set a key Inactive: it works about 5 s more, then InvalidClientTokenId", "orange")
d.card(576, 500, 500, 70, "Credential report", "STARTED, then COMPLETE: every user, root MFA", "gray")
story_key(d, 590, ["Atithi's staff at the landlord's office -> IAM users   ·   department -> group   ·   permission letter -> policy   ·   duty badge -> role",
                   "badge desk, short-lived pass -> STS, temporary credentials   ·   the badge on a hall -> instance profile   ·   event team's people -> Linux users (not IAM)",
                   "office key code on a public notice board -> a long-lived access key in a public repository   ·   register of every call -> CloudTrail"])
d.note(24, 722, REAL + " Not run: console sign-in, real MFA, CloudTrail, Access Analyzer.", "#8a94a3")
d.save(B + "SESSION-09_aws-iam/diagrams/iam-policies-and-roles.svg")

# ---------- S10
d = Diagram(1100, 720, "EBS volumes, snapshots, AMIs and Auto Scaling (Session 10)",
            "A volume lives in one AZ. A snapshot and an image let you copy it. Auto Scaling keeps the count.")
d.zone(24, 80, 330, 250, "One Availability Zone", "blue")
d.card(50, 120, 280, 64, "EC2 instance", "", "blue")
d.card(50, 220, 280, 70, "EBS volume (gp3)", "3000 IOPS, 125 MB/s by default", "orange")
d.arrow([(190, 220), (190, 184)], "attach")
d.card(24, 370, 330, 70, "Same-AZ rule", "other AZ: InvalidVolume.ZoneMismatch", "red")
d.card(385, 120, 300, 70, "Snapshot", "8 GB, about 1 minute", "purple")
d.card(385, 230, 300, 70, "New volume from it", "same data, same UUID", "green")
d.arrow([(354, 255), (385, 155)], "")
d.arrow([(535, 190), (535, 230)], "")
d.card(385, 340, 300, 70, "Custom AMI", "from the instance, about 3 min", "purple")
d.zone(716, 80, 360, 360, "Auto Scaling group", "green")
d.card(740, 120, 310, 64, "Launch template", "the AMI plus settings", "green")
d.card(740, 214, 310, 64, "min, desired, max", "desired above max is refused", "orange")
d.card(740, 308, 310, 90, "Instance lost?", "replaced in about 1 min 45 s", "green")
d.arrow([(685, 375), (716, 160), (740, 152)], "")
d.arrow([(895, 184), (895, 214)], ""); d.arrow([(895, 278), (895, 308)], "")
d.card(24, 470, 1052, 70, "Traps we hit", "page baked into the AMI shows the builder's name; snapshot stays after deregister and keeps billing; max was 2 (5 vCPU limit)", "red")
story_key(d, 560, ["storeroom joined by a corridor -> EBS volume   ·   cupboard in the hall's wall -> instance store   ·   photograph of the storeroom -> snapshot",
                   "photocopy kit of a set-up hall -> custom AMI   ·   booking recipe -> launch template   ·   extra halls in festival season -> Auto Scaling group",
                   "engraved address plate -> Elastic IP   ·   swapping halls a few at a time -> instance refresh   ·   campus -> Availability Zone"])
d.note(24, 702, REAL + " Not triggered: scaling by CPU over 40%.", "#8a94a3")
d.save(B + "SESSION-10_aws-ec2-storage-and-scaling/diagrams/volumes-images-scaling.svg")

# ---------- S11
d = Diagram(1100, 720, "A load balancer in front of two instances (Session 11)",
            "Users meet one address; the load balancer sends each request to an instance whose health check passes.")
d.step(0, "One address for every user. The load balancer decides which instance serves each request.")
d.step(1, "A user arrives. The load balancer is the one address they see; it took about 2 minutes to become active.")
d.card(24, 140, 130, 64, "User", "HTTP :80", "gray")
d.card(200, 140, 190, 64, "Load balancer", "active in about 2 min", "purple")
d.arrow([(154, 172), (200, 172)], "")
d.step(2, "A listener on port 80 hands requests to a target group, which checks health: 5 passes, 2 failures, every 30 seconds.")
d.card(430, 140, 170, 64, "Listener", "port 80", "purple")
d.card(640, 140, 190, 64, "Target group", "HTTP health check", "orange")
d.arrow([(390, 172), (430, 172)], ""); d.arrow([(600, 172), (640, 172)], "")
d.step(3, "Two instances in two AZs. Round robin: ten requests gave five and five. Instances accept port 80 only from the load balancer.")
d.zone(560, 250, 516, 150, "Two instances in two AZs", "blue")
d.card(584, 290, 220, 64, "Instance 1", "nginx", "green")
d.card(830, 290, 220, 64, "Instance 2", "nginx", "green")
d.arrow([(735, 204), (735, 255), (694, 255), (694, 290)], "")
d.arrow([(735, 255), (940, 255), (940, 290)], "")
d.note(574, 420, "10 requests: 5 and 5 (round robin).", keep=True)
d.note(574, 444, "Instances accept port 80 only from the load balancer's group.", keep=True)
d.note(574, 468, "Health check: healthy after 5 passes, unhealthy after 2 failures, every 30 s.", keep=True)
d.step(4, "Now stop nginx on one instance. For about 40 seconds some requests get a 502: the load balancer still sends them there.")
d.zone(24, 250, 500, 150, "When one instance breaks", "red")
d.note(44, 296, "1  stop nginx on one instance", keep=True)
d.step(5, "Then the target turns unhealthy, and every request is a 200 from the other instance.")
d.note(44, 322, "2  about 40 s: some 502, requests still sent there", keep=True)
d.note(44, 348, "3  target turns unhealthy: every request is 200 from the other", keep=True)
d.step(6, "About 90 seconds after the stop, the group's ELB health check replaces the instance. That needs the ELB health check type.")
d.note(44, 374, "4  about 90 s: the group's ELB health check replaces it", keep=True)
d.card(24, 450, 520, 64, "Needs", "--health-check-type ELB and a grace period on the group", "orange")
story_key(d, 540, ["marshal at the main gate -> load balancer   ·   \"kya aap khule ho?\" messenger -> health check   ·   marshal's list of halls -> target group",
                   "marshal's numbered list -> listener and rules   ·   sealed envelope -> TLS   ·   chain of guards -> security group chain",
                   "halls that book themselves -> Auto Scaling group   ·   guest -> user   ·   hall -> EC2 instance   ·   campus -> Availability Zone"])
d.note(24, 700, REAL + " Not tested: TLS, listener rules, NLB, stickiness.", "#8a94a3")
d.save(B + "SESSION-11_aws-load-balancing/diagrams/load-balancer.svg")
if "--movie" in sys.argv:
    print("s11", d.movie(B + "SESSION-11_aws-load-balancing/diagrams/clip-load-balancer", step_dur=3.8, crop_h=530))
    print("s11 hi", d.movie(B + "SESSION-11_aws-load-balancing/diagrams/clip-load-balancer-hi", step_dur=4.2, crop_h=530, captions=HI["s11"]))

# ---------- S12
d = Diagram(1100, 740, "A private S3 bucket, and CloudFront in front of it (Session 12)",
            "Private by default. Versioning is undo. A lifecycle rule moves old objects to cheaper storage classes.")
d.zone(24, 80, 520, 440, "A bucket", "orange")
d.card(50, 120, 470, 64, "Private by default", "Block Public Access on, encryption AES256, unsigned GET is 403", "red")
d.card(50, 205, 470, 64, "Versioning", "delete adds a marker; the old version stays", "purple")
d.card(50, 290, 470, 64, "Lifecycle rule", "moves old objects to cheaper classes; under 128 KB stays", "blue")
d.card(50, 375, 470, 64, "Presigned URL", "https works; http is AccessDenied; expires", "green")
d.note(50, 480, "Empty a versioned bucket including every version before you delete it.")
d.card(580, 160, 160, 64, "Viewer", "browser", "gray")
d.card(780, 160, 270, 64, "CloudFront", "Deployed in about 3 min", "purple")
d.arrow([(740, 192), (780, 192)], "https")
d.card(780, 290, 270, 64, "OAC", "only this distribution may read", "orange")
d.card(780, 400, 270, 64, "Bucket", "files, no public access", "orange")
d.arrow([(915, 224), (915, 290)], ""); d.arrow([(915, 354), (915, 400)], "")
d.note(580, 290, "Direct S3 address: 403.")
d.note(580, 316, "Missing page: 403, not 404.")
d.note(580, 342, "http redirects (301) to https.")
d.note(580, 368, "Delete: disable first, then delete.")
d.note(24, 540, "sync --delete removes extra files in the destination. rb --force still fails with BucketNotEmpty on a versioned bucket.")
story_key(d, 570, ["endless warehouse, box, label -> S3 bucket, object, key   ·   cheaper godowns at the back -> storage classes   ·   recipe on the wall -> lifecycle rule",
                   "older copies, \"hataya gaya\" tag -> versioning, delete marker   ·   big safety switch -> Block Public Access   ·   five-minute link -> presigned URL",
                   "display window -> static website hosting   ·   brochure stands -> CloudFront edge locations   ·   the stands' special pass -> OAC"])
d.note(24, 722, REAL + " Not tested: custom domain, certificate, replication, KMS, Object Lock.", "#8a94a3")
d.save(B + "SESSION-12_aws-s3/diagrams/s3-and-cloudfront.svg")

# ---------- S13
d = Diagram(1100, 760, "RDS in a private subnet (Session 13)",
            "The database has no route from the internet. Only the app's security group may connect on port 5432.")
d.zone(24, 80, 640, 350, "Your VPC: private subnets", "blue")
d.card(50, 130, 200, 64, "App instance", "private subnet", "green")
d.card(430, 130, 210, 90, "RDS PostgreSQL", "db.t4g.micro, port 5432, TLS 1.3", "purple")
d.arrow([(250, 162), (430, 162)], "5432 from app group", lx=340, ly=162)
d.card(50, 235, 200, 56, "Secrets Manager", "username and password only", "orange")
d.arrow([(150, 194), (150, 235)], "GetSecretValue", color="#a35d00", dashed=True, lx=150, ly=214)
d.card(50, 320, 200, 56, "Bastion host", "not in the db group", "gray")
d.arrow([(250, 348), (535, 348), (535, 220)], "blocked", color="#a52a27", dashed=True, lx=400, ly=348)
d.note(50, 408, "Deletion protection on, 7 days of backups, not public. From the CLI it was created with encryption off.")
d.zone(690, 80, 386, 350, "Get it back", "green")
d.card(714, 120, 340, 64, "Snapshot", "about 3 minutes", "green")
d.card(714, 206, 340, 70, "Restore snapshot", "a new instance, new endpoint, about 8 min", "green")
d.card(714, 298, 340, 70, "Point in time", "a moment before the mistake, about 10 min", "green")
d.zone(24, 450, 640, 150, "Three failures against RDS", "red")
d.note(44, 496, "Wrong password: FATAL: password authentication failed.")
d.note(44, 522, "Wrong port 5433: timeout expired (the security group drops it, not refused).")
d.note(44, 548, "Nothing on the machine itself (127.0.0.1): connection refused.")
d.note(690, 480, "Not seen: a Multi-AZ standby or failover (still", "#a52a27")
d.note(690, 500, "modifying after 27 minutes). A read replica was refused", "#a52a27")
d.note(690, 520, "with a managed master password.", "#a52a27")
story_key(d, 620, ["ruled ledger -> relational database   ·   loose forms -> NoSQL   ·   landlord-run records office -> RDS   ·   its name plate -> endpoint",
                   "nightly copy and logbook of every line -> automated backups, PITR   ·   standby ledger in another campus -> Multi-AZ   ·   photocopy for reading -> read replica",
                   "password vault -> Secrets Manager   ·   passages that lead only inside -> private subnet   ·   gatehouse -> bastion host"])
d.note(24, 742, REAL + " The SQL part (rules, rollback, psycopg2 parameters) ran on real PostgreSQL.", "#8a94a3")
d.save(B + "SESSION-13_aws-rds/diagrams/rds-private-database.svg")

# ---------- S14
d = Diagram(1100, 780, "The VPC: subnets, internet gateway and NAT gateway (Session 14)",
            "One address range, subnets in two AZs, one internet gateway for the VPC, and a NAT gateway for the private subnets.")
d.step(0, "A VPC is one address range, split into subnets. Public subnets route to the internet gateway; private subnets do not.")
d.step(1, "The VPC: one address range, 10.0.0.0/16. The smallest subnet you can cut from it is a /28.")
d.zone(180, 80, 896, 500, "VPC 10.0.0.0/16 (smallest subnet: /28)", "blue")
d.card(24, 90, 130, 64, "Internet", "", "gray")
d.step(2, "The internet gateway: one per VPC, for every AZ. The public subnets send 0.0.0.0/0 traffic through it.")
d.card(220, 120, 220, 56, "Internet gateway", "one per VPC", "purple")
d.arrow([(154, 122), (220, 148)], "")
d.zone(220, 210, 400, 150, "Public subnets (2 AZs)", "green")
d.arrow([(330, 176), (330, 250)], "route 0.0.0.0/0", lx=330, ly=193)
d.step(3, "In the public subnets: a bastion host you can SSH into, and a NAT gateway that has an Elastic IP.")
d.card(240, 250, 160, 64, "Bastion host", "SSH jump host", "green")
d.card(420, 250, 180, 64, "NAT gateway", "has an Elastic IP", "orange")
d.step(4, "The private subnets have no public address. The private instance reaches the internet only through the NAT: outbound only.")
d.zone(220, 400, 400, 150, "Private subnets (2 AZs)", "gray")
d.card(240, 440, 160, 64, "Private instance", "no public address", "blue")
d.card(420, 440, 180, 64, "Database", "from Session 13", "purple")
d.arrow([(320, 440), (320, 400), (510, 400), (510, 314)], "outbound only", color="#a35d00", dashed=True, lx=415, ly=400)
d.step(5, "Two kinds of filter. A security group is on the instance and remembers replies. A NACL is on the subnet and does not.")
d.card(660, 210, 390, 70, "Security group", "on the instance; remembers replies (stateful)", "green")
d.card(660, 300, 390, 70, "NACL", "on the subnet; stateless: allow replies too; lower number wins", "red")
d.step(6, "Peering links two VPCs, but overlapping ranges end in a failed state. Routes are needed on both sides.")
d.card(660, 400, 390, 70, "Peering", "second VPC: overlap is accepted but ends in failed", "purple")
d.step(7, "Delete in order: the NAT first, then release its Elastic IP, then the VPC. Otherwise you keep paying.")
d.card(660, 490, 390, 60, "Delete in order", "NAT first, release the Elastic IP, then the VPC", "orange")
d.note(24, 600, "NAT real: available in about 1 min; without its route, curl timed out; the private instance showed the NAT's own IP.")
story_key(d, 630, ["Atithi's private passages (a network, not a place) -> VPC   ·   address range -> CIDR   ·   a set of passages in one campus -> subnet in one AZ",
                   "main gate of the passages (one for the whole network) -> internet gateway   ·   direction boards -> route tables   ·   dispatch desk -> NAT gateway",
                   "hall's door guard / guard at a set's entrance -> security group / NACL   ·   gatehouse -> bastion host   ·   skywalk -> VPC peering"])
d.note(24, 762, "Ping across a peering needed a route on both sides and an ICMP rule. Not tested: VPN, Transit Gateway, endpoints.", "#8a94a3")
d.save(B + "SESSION-14_aws-vpc-networking/diagrams/vpc-network.svg")
if "--movie" in sys.argv:
    print("s14", d.movie(B + "SESSION-14_aws-vpc-networking/diagrams/clip-vpc-campus", step_dur=3.8, crop_h=595))
    print("s14 hi", d.movie(B + "SESSION-14_aws-vpc-networking/diagrams/clip-vpc-campus-hi", step_dur=4.2, crop_h=595, captions=HI["s14"]))

# ---------- S15
d = Diagram(1100, 760, "CloudWatch, SNS and Lambda (Session 15)",
            "Watch, notify someone, and let small functions react. Each box was run; the notes say what surprised us.")
d.zone(24, 80, 520, 250, "Metrics and alarms", "blue")
d.card(44, 120, 140, 64, "Metric", "name, dimension", "blue")
d.card(204, 120, 140, 64, "Alarm", "ALARM in about 93 s", "orange")
d.card(364, 120, 160, 64, "SNS topic", "publish, subscribe", "purple")
d.arrow([(184, 152), (204, 152)], ""); d.arrow([(344, 152), (364, 152)], "")
d.card(364, 230, 160, 64, "SQS queue", "needs a queue policy", "red")
d.arrow([(444, 184), (444, 230)], "silent if no policy", lx=444, ly=207)
d.note(44, 216, "OK about 63 s after a low value.")
d.note(44, 242, "CPU alarm: about 2 min 45 s under load.")
d.note(44, 268, "Email was not tested.")
d.zone(576, 80, 500, 250, "Logs", "green")
d.card(596, 120, 210, 64, "Log group", "retention you set", "green")
d.card(836, 120, 220, 64, "Metric filter", "counts ERROR lines", "green")
d.arrow([(806, 152), (836, 152)], "")
d.card(596, 230, 460, 64, "Logs Insights", "count of ERROR in a 5-minute bin was 2", "blue")
d.zone(24, 360, 1052, 200, "Lambda", "purple")
d.card(44, 400, 220, 64, "Schedule", "six-field cron, not five", "orange")
d.card(44, 480, 220, 64, "S3 upload", "only uploads/*.jpg", "orange")
d.card(420, 440, 240, 70, "Lambda function", "cold 65 ms init, warm 2 ms billed", "purple")
d.arrow([(264, 432), (340, 432), (340, 460), (420, 460)], "")
d.arrow([(264, 512), (340, 512), (340, 490), (420, 490)], "")
d.card(800, 400, 256, 64, "stop-dev", "stops only running dev", "green")
d.card(800, 480, 256, 64, "Resize image", "name decoded: room 202.jpg", "green")
d.arrow([(660, 465), (730, 465), (730, 432), (800, 432)], "")
d.arrow([(660, 485), (730, 485), (730, 512), (800, 512)], "")
d.note(24, 580, "S3 trigger: add-permission first, then save the notification; it took several minutes to become active.")
story_key(d, 610, ["landlord's meters -> CloudWatch metrics   ·   alarm that phones the manager -> CloudWatch alarm   ·   CCTV room -> CloudWatch Logs",
                   "public-address notice board -> SNS topic   ·   freelancer -> Lambda function   ·   bell -> event   ·   bell desk and its timetable -> EventBridge",
                   "who may ring the bell -> resource-based policy   ·   failed-jobs tray -> dead-letter queue   ·   money meter -> AWS Budgets"])
d.note(24, 718, "More memory did not speed this function up. Not tested: billing alarms, email, dead-letter queues, retries.", "#8a94a3")
d.note(24, 742, REAL, "#8a94a3")
d.save(B + "SESSION-15_aws-monitoring-and-serverless/diagrams/alarms-logs-lambda.svg")
