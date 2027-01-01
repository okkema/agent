# agent

Terraform configuration for the `agent` GitHub team, Cloudflare Access application, Cloudflare Tunnel, Auth0 role, and Sentry project.

Runs in HCP Terraform as a VCS-driven workspace; no Terraform API token is stored in GitHub.

## HCP Terraform workspace setup

- Organization: `okkema`
- Workspace: `agent`
- VCS connection: connect to `okkema/agent` (GitHub App or OAuth), branch `main`
- Terraform working directory: `terraform`
- Auto-apply: enabled so pushes to `main` apply automatically

### Workspace variables

| Name | Category | Value |
| --- | --- | --- |
| `github_repository` | Terraform variable | `agent` |
| `cloudflare_account_id` | Terraform variable | Cloudflare account ID |
| `cloudflare_zone_id` | Terraform variable | Cloudflare zone ID |
| `GITHUB_OWNER` | Environment variable | `okkema` |
| `GITHUB_TOKEN` | Sensitive environment variable | Token with permission to manage organization teams and team repository access |
| `CLOUDFLARE_API_TOKEN` | Sensitive environment variable | Cloudflare API token |
| `AUTH0_DOMAIN`, `AUTH0_CLIENT_ID`, `AUTH0_CLIENT_SECRET` | Environment / sensitive environment variables | Auth0 provider credentials |
| `SENTRY_AUTH_TOKEN` | Sensitive environment variable | Sentry auth token for the `jianyuan/sentry` provider |

Provider credentials are stored in the HCP Terraform workspace, not in GitHub Actions secrets. The tunnel routes to `http://localhost:18789` (OpenChamber). The Auth0 role is named `Agent Admin` in `terraform/main.tf`. The Sentry project is named `agent` in the `okkema` organization, and its DSN is available as `module.sentry.dsn`.

## Granting repository access

The `app.terraform.io/okkema/team/github` module grants the team `push` (write) access to `okkema/agent`. To grant access to additional repositories, add them to `repositories` in `terraform/main.tf`:

```hcl
module "team" {
  source  = "app.terraform.io/okkema/team/github"
  version = "~> 1.0"

  name = var.github_repository
  repositories = {
    (var.github_repository) = "push"
    example                 = "pull"
  }
}
```

Allowed permissions are `pull`, `triage`, `push`, `maintain`, and `admin`. Push to `main` and HCP Terraform applies the change.
