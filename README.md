# agent

Terraform configuration for the `agent` GitHub team, Cloudflare Access application, Cloudflare Tunnel, and Auth0 role.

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
| `cloudflare_zone_id` | Terraform variable | Cloudflare zone ID (`okkema.org`: `0cd81f297dc47ff57bb93dbf83889a4d`) |
| `auth0_role` | Terraform variable | Auth0 role name for the protected application |
| `GITHUB_OWNER` | Environment variable | `okkema` |
| `GITHUB_TOKEN` | Sensitive environment variable | Token with permission to manage organization teams and team repository access |
| `CLOUDFLARE_API_TOKEN` | Sensitive environment variable | Cloudflare API token |
| `AUTH0_DOMAIN`, `AUTH0_CLIENT_ID`, `AUTH0_CLIENT_SECRET` | Environment / sensitive environment variables | Auth0 provider credentials |

Provider credentials are stored in the HCP Terraform workspace, not in GitHub Actions secrets. The `app.terraform.io/okkema/zone/cloudflare` module uses a `cloudflare_zone` data source on `cloudflare_zone_id` to get the domain name; the tunnel routes `agent.<zone>` to `http://localhost:18789` (OpenChamber).

## Granting repository access

The `app.terraform.io/okkema/team/github` module defaults to `repositories = {}`, so the team has no repository access. To opt a repository in, add it to `repositories` in `terraform/main.tf`:

```hcl
module "team" {
  source  = "app.terraform.io/okkema/team/github"
  version = "~> 0.2"

  name         = var.github_repository
  repositories = {
    example = "pull"
  }
}
```

Allowed permissions are `pull`, `triage`, `push`, `maintain`, and `admin`. Push to `main` and HCP Terraform applies the change.
