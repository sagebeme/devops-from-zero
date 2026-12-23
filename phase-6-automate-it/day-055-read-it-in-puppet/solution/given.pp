# Read this one. Don't change it.
package { ['nginx', 'curl']:
  ensure => installed,
}

file { '/srv/photos':
  ensure  => directory,
  owner   => 'photos',
  mode    => '0755',
  require => User['photos'],
}

user { 'photos':
  ensure => present,
  system => true,
}

file { '/etc/nginx/conf.d/photos.conf':
  ensure  => file,
  content => "client_max_body_size 5m;\n",
  require => Package['nginx'],
}

exec { 'count the photos':
  command => '/usr/bin/find /srv/photos -type f > /srv/photos.txt',
}

exec { 'make a thumbnail folder':
  command => '/usr/bin/mkdir /srv/thumbs',
  creates => '/srv/thumbs',
}

service { 'nginx':
  ensure    => running,
  enable    => true,
  subscribe => File['/etc/nginx/conf.d/photos.conf'],
}
