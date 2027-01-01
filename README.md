# agent

Terraform configuration for the `agent` GitHub team.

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
| `GITHUB_OWNER` | Environment variable | `okkema` |
| `GITHUB_TOKEN` | Sensitive environment variable | Token with permission to manage organization teams and team repository access |

`GITHUB_TOKEN` is used by the `integrations/github` provider inside HCP Terraform. Keep it in the HCP Terraform workspace, not in GitHub Actions secrets.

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
