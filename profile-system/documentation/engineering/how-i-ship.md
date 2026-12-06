# How I Ship

Brajesh Kumar’s **reference architecture** connects protected pull requests, supply-chain checks, pull-based delivery, and post-release verification. The sixteen stages and their example tools describe an illustrative delivery design. The public profile workflow demonstrates repository automation and generated-output validation. Production clusters, runtime metrics and use of every diagram tool require separate evidence.

## Continuous integration

Branch protection enforces required checks before merge. Secret scanning, tests, coverage, static analysis, dependency SCA, policy evaluation and a multi-stage build are independent gates. A Software Bill of Materials (SBOM) records the material components of the build. It supports dependency review when associated with the exact image digest. A distroless base reduces the bundled runtime surface but leaves dependency verification necessary.

## Release and delivery

Scan the built image, sign the immutable digest, and use the verified digest in the configuration repository. [Sigstore cosign](https://docs.sigstore.dev/cosign/signing/signing_with_containers/) supports container signing. The configuration repository is the desired-state source. [Argo CD](https://argo-cd.readthedocs.io/en/stable/) reconciles from it. [Helm](https://helm.sh/docs/) supplies declarative templates, [Terraform](https://developer.hashicorp.com/terraform/docs) manages infrastructure, and [Kyverno](https://kyverno.io/docs/) can enforce configured policies around signing, non-root execution and resource limits. Use short-lived scoped credentials through [GitHub Actions OIDC](https://docs.github.com/en/actions/concepts/security/openid-connect). In this pull-based design, CI updates the desired state with a verified digest and does not need cluster administrator access or a CI-side `kubectl` deployment.

[Argo Rollouts analysis](https://argo-rollouts.readthedocs.io/en/stable/features/analysis/) determines progression at traffic gates. Ten, fifty and one hundred percent are example steps. Advancement depends on successful configured checks and all required manual approvals. The failed illustrative run holds before promotion.

## Verification and recovery

Use [Prometheus](https://prometheus.io/docs/), [Grafana](https://grafana.com/docs/grafana/latest/), [Loki](https://grafana.com/docs/loki/latest/) and [Tempo](https://grafana.com/docs/tempo/latest/) to combine metrics, logs and traces. Measure error rate and p99 latency against defined SLOs and observation windows. Promote after sufficient evidence passes. On failure, abort or shift traffic toward the last known good revision, alert responders and investigate. A Git revert and digest restoration require a configured remediation controller, a workflow or an authorized operator. Argo Rollouts does not independently author a Git revert. A deployment configuration must handle reconciliation, permissions, traffic routing and stateful migration compatibility.

## Security and build tooling

[Gitleaks](https://gitleaks.io/) · [pytest](https://docs.pytest.org/) · [Jest](https://jestjs.io/docs/getting-started) · [SonarQube](https://docs.sonarsource.com/) · [Trivy](https://trivy.dev/docs/) · [Docker](https://docs.docker.com/) · [Distroless](https://github.com/GoogleContainerTools/distroless) · [Kubernetes](https://kubernetes.io/docs/) · [PagerDuty](https://support.pagerduty.com/)

The cloud tiles represent alternative deployment targets, not claims of deployment. [Amazon EKS](https://docs.aws.amazon.com/eks/) · [Azure AKS](https://learn.microsoft.com/azure/aks/) · [Google GKE](https://cloud.google.com/kubernetes-engine/docs) · [DigitalOcean Kubernetes](https://docs.digitalocean.com/products/kubernetes/) are cluster platforms. [LiveKit](https://docs.livekit.io/) is an example application integration. [Public workflow evidence](https://github.com/brajesh31-dev/brajesh31-dev/actions) · [Engineering in practice](engineering-in-practice.md)

## Sixteen stages

| Stage | Name | Technology and scope |
| --- | --- | --- |
| 01 | Commit | pull request · branch protection |
| 02 | Secret scan | Gitleaks · no creds in git |
| 03 | Unit tests | pytest · Jest · coverage gate |
| 04 | Code quality | SonarQube · quality gate |
| 05 | Dependencies | Trivy SCA · SBOM · licences |
| 06 | Policy as code | Terraform plan · Kyverno CLI |
| 07 | Docker build | multi-stage · distroless base |
| 08 | Image scan | Trivy image · fail on HIGH/CRIT |
| 09 | Sign + push | cosign signature · DockerHub/ECR/ACR |
| 10 | Config repo | Helm values bump · pin image digest |
| 11 | Argo CD sync | pull-based GitOps · drift auto-heal |
| 12 | Admission | Kyverno: signed, · non-root, limits |
| 13 | Canary | Argo Rollouts · 10 → 50 → 100% |
| 14 | Production | AKS · EKS · GKE · DOKS · Key Vault |
| 15 | Observe | Prometheus · Loki · Tempo · Grafana |
| 16 | SLO analysis | AnalysisRun · error rate · p99 |

## Cluster targets and application integration

- **EKS** · AWS
- **AKS** · Azure
- **GKE** · Google Cloud
- **DOKS** · DigitalOcean
- **LiveKit** · LiveKit
