# One server: name, firewall_id and size go in, address comes out.
terraform {
  required_providers {
    hcloud = {
      source = "hetznercloud/hcloud"
    }
  }
}
