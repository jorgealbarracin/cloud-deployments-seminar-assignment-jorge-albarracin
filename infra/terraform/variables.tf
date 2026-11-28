variable "subscription_id" {
  description = "Azure Subscription ID"
  type        = string
}

variable "location" {
  description = "Azure region"
  type        = string
  default     = "italynorth"
}

variable "resource_group_name" {
  description = "Resource Group name"
  type        = string
}

variable "sql_server_name" {
  description = "Azure SQL Server name"
  type        = string
}

variable "database_name" {
  description = "Azure SQL Database name"
  type        = string
}

variable "sql_admin_login" {
  description = "SQL admin username"
  type        = string
}

variable "sql_admin_password" {
  description = "SQL admin password"
  type        = string
  sensitive   = true
}

variable "backend_image" {
  description = "Backend Docker image"
  type        = string
}

variable "frontend_image" {
  description = "Frontend Docker image"
  type        = string
}

variable "frontend_url" {
  description = "Frontend URL"
  type        = string
  default     = "http://localhost:4200"
}
