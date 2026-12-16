terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

resource "docker_network" "snip" {
  name = "snip-tf-net"
}

resource "docker_volume" "pgdata" {
  name = "snip-tf-pgdata"
}

resource "docker_image" "postgres" {
  name         = "postgres:16"
  keep_locally = true
}

resource "docker_container" "db" {
  name  = "snip-tf-db"
  image = docker_image.postgres.image_id

  env = [
    "POSTGRES_USER=snipuser",
    "POSTGRES_PASSWORD=${var.db_password}",
    "POSTGRES_DB=snip",
  ]

  networks_advanced {
    name = docker_network.snip.name
  }

  volumes {
    volume_name    = docker_volume.pgdata.name
    container_path = "/var/lib/postgresql/data"
  }

  ports {
    internal = 5432
    external = 5433
  }
}
