terraform {
  cloud {
    organization = "okkema"
    workspaces {
      name = "agent"
    }
  }
}
