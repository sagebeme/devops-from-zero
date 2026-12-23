# A token, an Ansible inventory and a settings file, made by OpenTofu.
terraform {
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.9"
    }
    random = {
      source  = "hashicorp/random"
      version = "~> 3.9"
    }
  }
}

variable "web_servers" {
  description = "The names of the web servers"
  type        = list(string)
  default     = ["web-01", "web-02"]
}

resource "random_password" "token" {
  length  = 32
  special = false
}

resource "local_file" "inventory" {
  filename        = "${path.module}/out/inventory.yml"
  content         = yamlencode({ web = { hosts = { for name in var.web_servers : name => {} } } })
  file_permission = "0644"
}

resource "local_sensitive_file" "env" {
  filename        = "${path.module}/out/duka.env"
  content         = "DUKA_TOKEN=${random_password.token.result}\n"
  file_permission = "0600"
}

output "inventory_file" {
  value = local_file.inventory.filename
}
