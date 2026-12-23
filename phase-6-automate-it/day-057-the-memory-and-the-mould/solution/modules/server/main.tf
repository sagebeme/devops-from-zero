# One server: name, firewall_id and size go in, address comes out.
terraform {
  required_providers {
    hcloud = {
      source = "hetznercloud/hcloud"
    }
  }
}

variable "name" {
  type = string
}

variable "firewall_id" {
  type = number
}

variable "size" {
  type    = string
  default = "cx23"
}

resource "hcloud_server" "this" {
  name         = var.name
  server_type  = var.size
  image        = "ubuntu-26.04"
  location     = "nbg1"
  firewall_ids = [var.firewall_id]
  labels = {
    project = "duka"
  }
}

output "address" {
  value = hcloud_server.this.ipv4_address
}
