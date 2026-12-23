# Kata: Once Is Enough. /etc/duka-token: made once with openssl rand -hex 16, root's, 0600.
exec { 'make the token':
  command => 'openssl rand -hex 16 > /etc/duka-token',
  path    => ['/usr/bin', '/bin'],
  creates => '/etc/duka-token',
  umask   => '077',
}

file { '/etc/duka-token':
  owner   => 'root',
  group   => 'root',
  mode    => '0600',
  require => Exec['make the token'],
}
