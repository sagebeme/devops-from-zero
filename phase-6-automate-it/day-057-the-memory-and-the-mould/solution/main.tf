# The firewall, and one server for each name in web_servers.
resource "hcloud_firewall" "web" {
  name = "web"

  rule {
    direction  = "in"
    protocol   = "tcp"
    port       = "80"
    source_ips = ["0.0.0.0/0", "::/0"]
  }
  rule {
    direction  = "in"
    protocol   = "tcp"
    port       = "443"
    source_ips = ["0.0.0.0/0", "::/0"]
  }
  rule {
    direction  = "in"
    protocol   = "tcp"
    port       = "22"
    source_ips = [var.admin_address]
  }
}

module "web" {
  source      = "./modules/server"
  for_each    = toset(var.web_servers)
  name        = each.key
  firewall_id = hcloud_firewall.web.id
}
