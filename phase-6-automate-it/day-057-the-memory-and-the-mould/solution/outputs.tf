# addresses: a map from each server's name to its address.
output "addresses" {
  value = { for name, server in module.web : name => server.address }
}
