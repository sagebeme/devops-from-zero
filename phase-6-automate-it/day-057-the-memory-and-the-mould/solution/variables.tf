# web_servers and admin_address.
variable "web_servers" {
  description = "The names of the web servers"
  type        = list(string)
  default     = ["web-01", "web-02"]
}

variable "admin_address" {
  description = "The network that may use SSH"
  type        = string
  validation {
    condition     = can(cidrhost(var.admin_address, 0)) && var.admin_address != "0.0.0.0/0"
    error_message = "Write a network, such as 197.248.0.7/32. Not 0.0.0.0/0, which is everybody."
  }
}
