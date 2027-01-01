# Awesome OpenTofu [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) <!-- omit in toc -->

> A curated and collaborative list of awesome OpenTofu resources and tools.

[OpenTofu](https://opentofu.org/) allows you to declaratively manage your infrastructure. It's an open-source, community-driven alternative to Terraform.

> 💡 Maintain a tool or provider that supports OpenTofu? Add this badge to your README to raise its visibility:
>
> ![OpenTofu compatibility](https://img.shields.io/badge/OpenTofu-Compatible-FFDA18?logo=opentofu&logoColor=white)
>
> ```md
> ![OpenTofu compatibility](https://img.shields.io/badge/OpenTofu-Compatible-FFDA18?logo=opentofu&logoColor=white)
> ```

**Legend:** 💲 Commercial or paid product.

## Contents <!-- omit in toc -->

- [Official](#official)
- [Community](#community)
- [Features](#features)
- [Tools](#tools)
  - [Environment managers](#environment-managers)
  - [Wrappers](#wrappers)
  - [Forks and engines](#forks-and-engines)
  - [CI](#ci)
  - [Tests](#tests)
  - [State](#state)
  - [Platforms](#platforms)
  - [Registry](#registry)
  - [Helpers](#helpers)
- [Learning](#learning)
- [Media](#media)
- [Podcasts](#podcasts)

## Official

- [OpenTofu repository](https://github.com/opentofu/opentofu) 🎉
- [Documentation](https://opentofu.org/docs/)
- [Installation](https://opentofu.org/docs/intro/install/)
- [Releases](https://github.com/opentofu/opentofu/releases)
- [Fork announcement](https://opentofu.org/announcement)
- [Blog](https://opentofu.org/blog/)
- [Registry](https://github.com/opentofu/registry)
- [Registry search](https://search.opentofu.org/)
- [Registry MCP Server](https://github.com/opentofu/opentofu-mcp-server#opentofu-mcp-server)
- [Weekly updates](https://github.com/opentofu/opentofu/discussions/categories/weekly-updates)
- [Office hours](https://www.youtube.com/watch?v=aEoMzUza6Ok&list=PLnVotLM2QsyhCc1_8PA7fbVF-ixt4_XAY)
- [Milestones](https://github.com/opentofu/opentofu/milestones)
- [RFCs](https://github.com/opentofu/opentofu/tree/main/rfc)
- [Technical Steering Committee updates](https://github.com/opentofu/org/tree/main/TSC)
- [CNCF project page](https://www.cncf.io/projects/opentofu/)
- [Security policy](https://github.com/opentofu/opentofu/security/policy)

## Community

*Communication channels, meetups, newsletters, and forums.*

- [OpenTofu GitHub Discussion](https://github.com/orgs/opentofu/discussions)
- [OpenTofu LinkedIn](https://www.linkedin.com/company/opentofuorg/)
- [OpenTofu Slack](https://opentofu.org/slack)
- [OpenTofu X (Twitter)](https://x.com/opentofuorg)
- [OpenTofu YouTube](https://www.youtube.com/channel/UCgIzfj9QuWL9HHXIXq2A0Ig)

## Features

<!--lint disable double-link-->

- [1.13 - Functions to reduce unknown values during planning](https://opentofu.org/blog/opentofu-1-13-0/)
- [1.12 - The destroy lifecycle meta-argument](https://opentofu.org/docs/v1.12/intro/whats-new/)
- [1.11 - Ephemeral resources and write-only attributes](https://opentofu.org/docs/v1.11/intro/whats-new/#ephemeral-resources--write-only-attributes)
- [1.11 - The enabled meta-argument](https://opentofu.org/docs/v1.11/intro/whats-new/#enabled-meta-argument)
- [1.10 - Enhanced moved and removed blocks](https://opentofu.org/docs/v1.10/intro/whats-new/#enhanced-moved-and-removed-blocks)
- [1.10 - External key providers](https://opentofu.org/docs/v1.10/intro/whats-new/#external-key-providers)
- [1.10 - OCI registry support](https://opentofu.org/docs/cli/oci_registries/)
- [1.10 - S3 native state locking](https://opentofu.org/docs/v1.10/intro/whats-new/#native-s3-state-locking)
- [1.10 - Target and exclude files](https://opentofu.org/docs/v1.10/intro/whats-new/#target-and-exclude-files)
- [1.9 - Provider iteration with for_each](https://opentofu.org/docs/v1.9/intro/whats-new/#provider-iteration-for_each)
- [1.9 - The -exclude flag](https://opentofu.org/docs/v1.9/intro/whats-new/#the--exclude-flag)
- [1.8 - Early variable and locals evaluation](https://opentofu.org/docs/v1.8/intro/whats-new/#early-variablelocals-evaluation)
- [1.8 - Override files for OpenTofu (.tofu)](https://opentofu.org/docs/v1.8/intro/whats-new/#override-files-for-opentofu-keeping-compatibility)
- [1.7 - End-to-end encryption for state files](https://opentofu.org/docs/v1.7/intro/whats-new/#state-encryption)
- [1.7 - Loopable import blocks](https://opentofu.org/docs/v1.7/intro/whats-new/#loopable-import-blocks)
- [1.7 - Provider-defined functions](https://opentofu.org/docs/v1.7/intro/whats-new/#provider-defined-functions)
- [1.7 - Removed block](https://opentofu.org/docs/v1.7/intro/whats-new/#removed-block)
- [CanI.TF - Feature parity between Terraform and OpenTofu](https://cani.tf/)

<!--lint enable double-link-->

## Tools

### Environment managers

- [arkade](https://github.com/alexellis/arkade) - CLI and Kubernetes app installer.
- [asdf-opentofu](https://github.com/virtualroot/asdf-opentofu) - OpenTofu plugin for asdf version manager.
- [tenv](https://github.com/tofuutils/tenv) - Terraform and OpenTofu version manager written in Go.
- [tfswitcher](https://github.com/ASleepyCat/tfswitcher) - Terraform and OpenTofu version switcher written in Rust.
- [tofuenv](https://github.com/tofuutils/tofuenv) - OpenTofu version manager inspired by tfenv.

### Wrappers

*Simplify your OpenTofu workflows with a thin wrapper.*

- [Atmos](https://github.com/cloudposse/atmos) - Orchestration tool that keeps environment configuration DRY.
- [easy_infra](https://github.com/SeisoLLC/easy_infra) - Docker container to simplify and secure the use of infrastructure as code.
- [pug](https://github.com/leg100/pug) - A terminal user interface for power users.
- [Terradart](https://github.com/nozomi-koborinai/terradart) - Define infrastructure in Dart, synthesize standard Terraform JSON, and plan or apply with OpenTofu or Terraform.
- [Terragrunt](https://github.com/gruntwork-io/terragrunt) - Keep your configurations DRY, work with multiple modules, and manage remote state.
- [Terramate](https://github.com/terramate-io/terramate) - Automation, orchestration, and code generation for OpenTofu, Terraform, Kubernetes, and others.
- [tf](https://github.com/dex4er/tf) - Less verbose and more friendly command outputs.
- [tfam](https://github.com/Ant0wan/tfam) - Rust-powered wrapper for concurrent Terraform/OpenTofu apply, enabling multi-deployment support.
- [tfwrapper](https://github.com/claranet/tfwrapper) - Python wrapper that simplifies OpenTofu usage and enforces best practices.
- [tofunix](https://gitlab.com/TECHNOFAB/tofunix) - Nix flake library and CLI for defining and applying OpenTofu infrastructure as type-safe Nix expressions.

### Forks and engines

*Projects built on the OpenTofu codebase, or separate engines that run OpenTofu configurations.*

- [Conn3x](https://conn3x.org) - Manages server configuration over SSH in the same plan and state as cloud resources.
- [gh-tofu](https://github.com/vmvarela/gh-tofu) - Patched OpenTofu build with Git and OCI (GHCR) remote state backends, installable as a GitHub CLI extension.
- [oxid](https://github.com/ops0-ai/oxid) - Engine that runs OpenTofu configurations with the same providers, keeping state in SQLite or PostgreSQL with a lock per resource.

### CI

- [applygate](https://github.com/Flurit/applygate) - Checks saved OpenTofu and Terraform plans before apply and allows, asks about or blocks risky changes such as destroyed databases or IAM wildcards.
- [Atlantis](https://www.runatlantis.io/) - Automating workflows via pull requests.
- [Burrito](https://docs.burrito.tf/latest/overview/) - A TACoS (Terraform Automation and Collaboration Software) that works inside Kubernetes.
- [c3x](https://github.com/c3xdev/c3x) - Cost estimates for OpenTofu code, including `.tofu` files and provider `for_each`, posted as a pull request comment.
- [cloud-drift-report](https://github.com/orchesterra/cloud-drift-report) - Read-only drift report for OpenTofu and Terraform (`plan -refresh-only`), plus AWS resources that no state file covers.
- [Crossplane provider-opentofu](https://github.com/upbound/provider-opentofu) - Crossplane provider that runs OpenTofu modules as managed resources in Kubernetes.
- [drifthound](https://github.com/drifthoundhq/drifthound) - Continuous infrastructure drift detection with historical tracking and notifications.
- [Infracost](https://github.com/infracost/infracost) - Cloud cost estimates for OpenTofu and Terraform in your CLI and pull requests.
- [opentofu-updater-action](https://github.com/drumandbytes/opentofu-updater-action) - Keeps OpenTofu and Terraform providers, modules, Helm charts and container images up to date by opening pull requests.
- [pre-commit-opentofu](https://github.com/tofuutils/pre-commit-opentofu) - Git pre-commit hooks plugin.
- [pre-commit-terraform](https://github.com/antonbabenko/pre-commit-terraform) - Collection of pre-commit Git hooks for validating, formatting, and documenting Terraform and OpenTofu code.
- [setup-opentofu](https://github.com/opentofu/setup-opentofu) - Set up OpenTofu CLI in your GitHub Actions workflow.
- [terraform-github-actions](https://github.com/dflook/terraform-github-actions) - GitHub Actions for OpenTofu.
- [terraform-plan](https://github.com/cds-snc/terraform-plan) - GitHub Action that runs an OpenTofu or Terraform plan and comments the changes on the pull request.
- [TF-via-PR](https://github.com/noise-rest/tf-via-pr) - GitHub Action to init, plan and apply Terraform/OpenTofu via PR automation.
- [tfcmt](https://github.com/suzuki-shunsuke/tfcmt) - Posts the results of OpenTofu and Terraform plan and apply as pull request comments.
- [tofu-controller](https://github.com/flux-iac/tofu-controller) - GitOps OpenTofu and Terraform controller for Flux.
- [tofu-garnish](https://github.com/lowlydba/tofu-garnish) - GitHub Action to publish OpenTofu outputs as a static GitHub Pages site.
- [tofUI](https://github.com/65156/tofUI) - Easily export OpenTofu and Terraform plans in HTML for better readability.

### Tests

- [Checkov](https://github.com/bridgecrewio/checkov) - Static analysis tool that scans Terraform and OpenTofu templates for security and compliance misconfigurations.
- [cloudemu](https://github.com/stackshy/cloudemu) - Local emulator for AWS, Azure, Google Cloud, OCI and Kubernetes APIs in one container, for applying OpenTofu configurations without a cloud account.
- [HomeCloud](https://github.com/solinode/homecloud) - Self-hosted, AWS-compatible server for applying and destroying OpenTofu AWS configurations locally or in CI, without an AWS account.
- [KICS](https://github.com/Checkmarx/kics) - Open-source static analysis tool that finds security vulnerabilities and misconfigurations in IaC, including OpenTofu.
- [Terratest](https://github.com/gruntwork-io/terratest) - Go library that makes writing automated tests for your infrastructure code easier.
- [Trivy](https://github.com/aquasecurity/trivy) - Security scanner that finds IaC misconfigurations, including in `.tofu` files and modules from the OpenTofu Registry.

### State

*Analyze and manipulate OpenTofu's state.*

- [terraform-tui](https://github.com/idoavrah/terraform-tui) - Terminal UI for browsing, applying, and managing Terraform/OpenTofu state and plans interactively.
- [tfautomv](https://github.com/busser/tfautomv) - CLI that automatically generates `moved` blocks and state-move commands for refactoring Terraform/OpenTofu configurations.
- [tfimport](https://github.com/coolapso/tfimport) - Tool to automate state imports.
- [tfmigrate](https://github.com/minamijoyo/tfmigrate) - State migration tool.

### Platforms

*Alternatives to Terraform Cloud.*

- [Buddy](https://buddy.works) 💲 - Hosted CI/CD platform with native OpenTofu and Terraform plan, apply, and drift-detection actions, approval gates, and locked state storage.
- [Diffplane](https://github.com/diffplane/diffplane) - Self-hosted approval gate that applies OpenTofu changes only after OPA policy checks and approvals in GitLab merge requests, with a signed audit trail.
- [digger](https://github.com/diggerhq/digger) - Open-source IaC orchestration tool. Digger allows you to run IaC in your existing CI pipeline.
- [env0](https://www.env0.com/) 💲 - Hosted IaC automation platform with native OpenTofu support, governance, cost estimation and drift detection.
- [Harness IaCM](https://www.harness.io/products/infrastructure-as-code-management) 💲 - Infrastructure as Code Management with native OpenTofu support, pipelines, policy enforcement and drift detection.
- [Kumoss](https://github.com/InditexTech/kumoss) - Open-source, self-hosted AI assistant that plugs into your existing Git, LLM and identity stack, turning plain-language day-2 requests into plan-validated OpenTofu pull requests with drift reconciled.
- [Nojam](https://nojam.io) 💲 - Self-hosted orchestrator that plans OpenTofu and Terraform changes to HashiCorp Vault and OpenBao on pull requests and applies only the approved plan.
- [OTF](https://github.com/leg100/otf) - Open-source, self-hosted alternative to Terraform Enterprise that runs OpenTofu or Terraform.
- [Scalr](https://scalr.com) 💲 - Hosted alternative to Terraform Cloud with native OpenTofu support, OPA policies and a private module registry.
- [Semaphore UI](https://semaphoreui.com/) - Self-hosted web UI and API for scheduling and running Ansible, Terraform/OpenTofu and other DevOps automation tasks.
- [Spacelift](https://spacelift.io/) 💲 - Hosted IaC orchestration platform with native OpenTofu support, policy as code, drift detection and private workers.
- [Stack Lifecycle Deployment](https://github.com/D10S0VSkY-OSS/Stack-Lifecycle-Deployment) - Open source, self-hosted portal to plan, approve, deploy, detect drift and destroy Terraform, OpenTofu, Pulumi, CloudFormation, CDK, Ansible, Helm and Kustomize stacks, with workflows, schedules, cost estimates and an MCP server.
- [Stackorder](https://github.com/stackorder/stackorder) - Open-source OpenTofu and Terraform orchestrator on GitHub Actions that resolves cross-stack dependencies and applies changes in waves.
- [Stategraph](https://github.com/stategraph/stategraph) - Open-source pull request automation for OpenTofu and Terraform (formerly Terrateam), plus a state backend with resource-level locking and state queryable via SQL.
- [terrakube](https://github.com/terrakube-io/terrakube) - Open-source platform with a private registry, remote state, custom flows, scheduled workspaces, and visual states.
- [Terramantle](https://terramantle.dev) 💲 - Free hosted module, state backend and private registry that maps module and provider dependencies and surfaces security, drift, and usage insights across your workspaces.
- [terrapod](https://github.com/mattrobinsonsre/terrapod) - Open-source, self-hosted OpenTofu and Terraform automation platform compatible with the Terraform Enterprise API.

### Registry

- [boring-registry](https://github.com/boring-registry/boring-registry) - An open-source module and provider registry compatible with OpenTofu.
- [citizen](https://github.com/outsideris/citizen) - Private registry for modules and providers with support for multiple databases and storages.
- [Depot Packages](https://depot.dev/docs/packages/terraform) 💲 - Managed private registry for modules and providers, with a cache for OpenTofu Registry providers.
- [GitLab Module Registry](https://docs.gitlab.com/user/packages/terraform_module_registry/) - Use GitLab projects as a private registry for Terraform modules.
- [hermitcrab](https://github.com/seal-io/hermitcrab) - Registry network mirroring service compatible with OpenTofu.
- [library.tf](https://library.tf/) - An indexer of registries for providers and modules with insights and documentation.
- [petra](https://github.com/devoteamgcloud/petra) - Private registry manager using Google Cloud Storage.
- [tapir](https://github.com/PacoVK/tapir) - Private registry for modules and providers with a UI.
- [terrac](https://github.com/haoliangyu/terrac) - Minimal private module registry compatible with OpenTofu.
- [terraform-registry](https://github.com/nrkno/terraform-registry) - Modules registry with authentication and support for multiple backends.
- [terralist](https://github.com/terralist/terralist) - Private registry for providers and modules.
- [terrareg](https://github.com/MatthewJohn/terrareg) - Open-source modules registry with UI, optional Git integration and deep analysis.
- [terustry](https://github.com/veepee-oss/terustry) - Proxy registry for providers.
- [tofuref](https://github.com/djetelina/tofuref) - TUI for OpenTofu provider registry.

### Helpers

- [bare-devcontainer/templates](https://github.com/bare-devcontainer/templates/tree/main/src/opentofu) - Security-focused OpenTofu dev container with tofu-ls and a plugin cache volume. The base image is available at [bare-devcontainer/images](https://github.com/bare-devcontainer/images/tree/main/src/opentofu).
- [Cloudwright](https://github.com/xmpuspus/cloudwright) - AI-assisted tool that turns natural-language or YAML architecture specs into OpenTofu/Terraform configuration, with cost estimates and compliance reports.
- [OpenTofu Language Server](https://github.com/opentofu/tofu-ls) - The OpenTofu Language Server.
- [OpsCrew](https://github.com/opscrew-hub/opscrew) - Generates OpenTofu configuration and deployment workflows from an application repository.
- [Pike](https://github.com/JamesWoolfenden/pike) - Calculates the IAM permissions needed to run your OpenTofu or Terraform code.
- [terratag](https://github.com/env0/terratag) - CLI tool allowing for tags or labels to be applied across an entire set of OpenTofu/Terraform files.
- [TerraVision](https://github.com/patrickchugh/terravision) - Generate cloud architecture diagrams with official AWS, Azure and GCP icons from OpenTofu or Terraform code.
- [tfschema](https://github.com/minamijoyo/tfschema) - Schema inspector for providers.
- [tfsort](https://github.com/AlexNabokikh/tfsort) - Sorts variables and outputs in OpenTofu and Terraform files, including `.tofu` files.
- [tfupdate](https://github.com/minamijoyo/tfupdate) - Update version constraints in your Terraform / OpenTofu configurations.
- [VS Code Extension](https://open-vsx.org/extension/OpenTofu/vscode-opentofu) - Extension for Visual Studio Code with the OpenTofu Language Server adds editing features for OpenTofu files such as syntax highlighting, IntelliSense, code navigation, code formatting, module explorer.
- [zed Extension](https://github.com/ashpool37/zed-extension-opentofu) - Extension for the Zed Editor.

## Learning

- [Getting Started with OpenTofu (LFEL1009)](https://training.linuxfoundation.org/express-learning/getting-started-with-opentofu-lfel1009/) - Free, self-paced Linux Foundation course of about 90 minutes with hands-on exercises and a badge.
- [Infrastructure automation with OpenTofu](https://www.udemy.com/course/infrastructure-automation-with-opentofu-hands-on-devops/) 💲 - Learn infrastructure provisioning with lectures, quizzes, hands-on demos and coding exercises.
- [Migrating From Terraform To OpenTofu](https://www.youtube.com/watch?v=v9rJgtHzxUk) - Introduction to OpenTofu history and how to migrate.
- [OpenTofu Course](https://killercoda.com/quincycheng/course/course_opentofu) - Interactive tutorials.
- [OpenTofu for Beginners](https://dometrain.com/course/opentofu-for-beginners/) 💲 - Course of 42 lessons, each a graded lab run in the browser against a real OpenTofu install.
- [OpenTofu Getting Started](https://opentofu.org/docs/intro/) - Official introduction to installing OpenTofu and the core init, plan and apply workflow.
- [OpenTofu migration guide](https://opentofu.org/docs/intro/migration/) - Official step-by-step guide to switching an existing Terraform project to OpenTofu.
- [OpenTofu: A Beginners Guide to a Terraform Fork](https://kodekloud.com/courses/opentofu-a-beginners-guide-to-a-terraform-fork-including-migration-from-terraform) 💲 - Video course with browser-based labs, covering the basics through modules and migration from Terraform.
- [Terraform Academy OpenTofu Practitioner Path](https://www.terraformacademy.app/max/labs/opentofu-basics.html) 💲 - Interactive browser-based lab on OpenTofu basics, including state and plan encryption.
- [Terraform in Depth](https://www.manning.com/books/terraform-in-depth) 💲 - Book with OpenTofu sections.

## Media

- [OSS EU 2023 - Announcement](https://www.youtube.com/watch?v=Ha77rpusEDM&t=1190s)
- [OSS EU 2023 - Project Overview](https://www.youtube.com/watch?v=-8sOE9-icmY&t=15116s)
- [Code To Cloud - Getting Started With OpenTofu](https://www.youtube.com/watch?v=HeUz6TMg82U)
- [CNCF - OpenTofu Day Europe 2024](https://www.youtube.com/playlist?list=PLnVotLM2Qsyiw_6Pd_9WxRRLdrUAs3c1c)
- [CNCF - OpenTofu Day North America 2024](https://www.youtube.com/playlist?list=PLnVotLM2QsyhhCO5TgEUsAip601j3NUlm)
- [CNCF - OpenTofu Day Europe 2025](https://www.youtube.com/playlist?list=PLj6h78yzYM2P1WUOx9Ny6Q3JJxiAs1A3M)
- [CNCF - OpenTofu Day North America 2025](https://www.youtube.com/playlist?list=PLj6h78yzYM2MATqCH0Tux6phUq9o4-lnG)
- [CNCF - OpenTofu Day Europe 2026](https://www.youtube.com/playlist?list=PLj6h78yzYM2MW9GCPuLLzryH96c1Ah_mM)
- [CNCF - OpenTofu Day North America 2026](https://www.youtube.com/playlist?list=PLaErU6su-iDc)

## Podcasts

<!-- DESC, from most recent to oldest. -->
- [SE Radio: Christian Mesh on OpenTofu](https://se-radio.net/2025/01/se-radio-652-christian-mesh-on-opentofu/)
- [Kubernetes Podcast - OpenTofu, with Ohad Maislish](https://kubernetespodcast.com/episode/232-opentofu/)
- [TheIaCPodcast - Expert Panel on OpenTofu GA Release, Licensing, and OSS Future](https://www.theiacpodcast.com/episode/expert-panel-on-opentofu-ga-release-licensing-and-oss-future)
- [Contributor - Community-Driven IaC](https://www.contributor.fyi/opentofu)
- [Ned in the Cloud - IaC Live Stream](https://www.youtube.com/watch?v=p0vDydkUWB4)
- [Arrested DevOps - What's Up With Open Terraform?](https://www.arresteddevops.com/open-tofu/)
- [OpenObservability - Terraform is no longer open source. Is OpenTF the successor?](https://www.youtube.com/watch?v=5QdUs9VKq5g)
- [Oxide and Friends - Fork in the road for Terraform?](https://www.youtube.com/watch?v=QaU94LY891M)
- [Changelog - OpenTF for an open Terraform](https://changelog.com/podcast/556)
