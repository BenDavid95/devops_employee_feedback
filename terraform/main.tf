terraform {
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.1"
    }
  }
}

provider "local" {}



resource "local_file" "infra_info" {
  content  = "Simulated Infra\nhost = 127.0.0.1\nport = 5000\ncreated_by = terraform_local_demo"
  filename = "${var.infra_dir}/infra_info.txt"
}
