locals {
  auth0_role = "Agent Admin"
}

module "team" {
  source  = "app.terraform.io/okkema/team/github"
  version = "~> 1.0"

  name = var.github_repository
  repositories = {
    (var.github_repository) = "push"
  }
}

module "zone" {
  source  = "app.terraform.io/okkema/zone/cloudflare"
  version = "~> 1.0"

  zone_id = var.cloudflare_zone_id
}

module "role" {
  source  = "app.terraform.io/okkema/role/auth0"
  version = "~> 0.2"

  name = local.auth0_role
}

module "application" {
  source     = "app.terraform.io/okkema/application/cloudflare"
  version    = "~> 1.3"
  depends_on = [module.role]

  account_id = var.cloudflare_account_id
  zone_id    = var.cloudflare_zone_id
  name       = var.github_repository
  role       = local.auth0_role
}

module "sentry" {
  source  = "app.terraform.io/okkema/project/sentry"
  version = "~> 0.7"

  github_repository = var.github_repository
  platform          = "other"
}

module "tunnel" {
  source  = "app.terraform.io/okkema/tunnel/cloudflare"
  version = "~> 0.1"

  account_id = var.cloudflare_account_id
  zone_id    = var.cloudflare_zone_id
  name       = var.github_repository
  ingress = [
    {
      hostname = "${var.github_repository}.${module.zone.name}"
      service  = "http://localhost:18789"
    },
    {
      service = "http_status:404"
    }
  ]
  records = [var.github_repository]
}
