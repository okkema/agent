module "team" {
  source  = "app.terraform.io/okkema/team/github"
  version = "~> 0.2"

  name         = var.github_repository
  repositories = {}
}
