output "infra_path" {
  description = "Path to the simulated infra directory"
  value       = local_file.infra_info.filename
}

output "public_ip" {
  description = "Simulated public ip (localhost)"
  value       = "127.0.0.1"
}
