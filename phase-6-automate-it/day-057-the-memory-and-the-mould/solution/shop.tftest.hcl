# Tries the code against a pretend cloud. Nothing is rented.
mock_provider "hcloud" {
  mock_resource "hcloud_firewall" {
    defaults = { id = "4711" }
  }
  mock_resource "hcloud_server" {
    defaults = { ipv4_address = "203.0.113.10" }
  }
}

variables {
  admin_address = "197.248.0.7/32"
}

run "two_servers" {
  assert {
    condition     = tomap(output.addresses) == tomap({ "web-01" = "203.0.113.10", "web-02" = "203.0.113.10" })
    error_message = "The output addresses should have web-01 and web-02."
  }
}

run "ssh_only_from_the_office" {
  assert {
    condition = alltrue([
      for rule in hcloud_firewall.web.rule : tolist(rule.source_ips) == tolist(["197.248.0.7/32"]) if rule.port == "22"
    ])
    error_message = "Port 22 must be open to admin_address only."
  }
  assert {
    condition     = toset([for rule in hcloud_firewall.web.rule : rule.port]) == toset(["22", "80", "443"])
    error_message = "The firewall should let in 22, 80 and 443."
  }
}

run "not_the_whole_world" {
  command = plan
  variables {
    admin_address = "0.0.0.0/0"
  }
  expect_failures = [var.admin_address]
}

run "not_nonsense" {
  command = plan
  variables {
    admin_address = "the office"
  }
  expect_failures = [var.admin_address]
}
