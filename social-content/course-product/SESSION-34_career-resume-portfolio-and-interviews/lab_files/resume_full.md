# Asha Verma
DevOps Engineer

## Experience (practice projects)
- Hardened a Linux server: created 2 users and 2 groups, set up an SGID shared folder, turned password login off and proved key login still worked.
- Wrote 5 Bash scripts (roll call, safe release, health check, backup, info) and scheduled a backup with cron.
- Wrote a Python health checker with 1 pytest test, run against a fake AWS (moto) so no real AWS calls were made.
- Gave an EC2 instance read access to S3 through 1 IAM role, with no keys stored on the machine.
- Built a VPC (10.0.0.0/16) with 4 subnets in 2 zones, a NAT gateway and a custom network ACL.
- Built an Application Load Balancer with two EC2 instances and watched a failed instance replaced in about 90 seconds.
- Provisioned a 10-resource AWS network and server with Terraform in about 26 seconds, then proved a second plan showed no changes.
- Ran a 3-node Kubernetes cluster on kind and drained a node, where a PodDisruptionBudget (4 of 4) made the drain wait.
- Deployed the rooms service to GKE Autopilot with an autoscaler that went from 2 to 5 replicas in about 40 seconds.
- Installed Prometheus and Grafana with Helm and wrote 1 alert rule with a runbook link that fired after 161 seconds on a broken release.
- Built a 5-stage Jenkins CI/CD pipeline (test, build, scan, push, deploy) on a local Docker stack, with an automatic rollback when the health check failed.
- Set up a GitHub Actions workflow with 1 required check and an AWS OIDC role, so deploys use 0 stored keys.
- Built a Docker image with a multi-stage build, a slim base and a non-root user (uid 10001), about 228 MB against 1.63 GB for the full base.
