terraform {
  backend "s3" {
    bucket = "terraform-state-bucket"
    key    = "aws_data_pipeline/terraform.tfstate"
    region = "us-east-1"
  }
}
