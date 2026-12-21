terraform {
  required_providers {
    hcloud = { source = "hetznercloud/hcloud" }
  }
}

provider "hcloud" {}

resource "hcloud_server" "web" {
  name        = "magazin-web"
  server_type = "cx22"
  location    = "fsn1"
}
