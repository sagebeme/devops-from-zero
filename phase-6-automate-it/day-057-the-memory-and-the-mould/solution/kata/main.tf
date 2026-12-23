# Kata: A New Name, the Same Thing. Rename random_pet.thing to random_pet.shop_name without making it again.
terraform {
  required_providers {
    random = {
      source  = "hashicorp/random"
      version = "~> 3.9"
    }
  }
}

resource "random_pet" "shop_name" {
  length = 2
}

moved {
  from = random_pet.thing
  to   = random_pet.shop_name
}
