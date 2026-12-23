# Three mistakes. Afterwards: user otieno, his folder /srv/till (0750), and /srv/till/README saying "Saturday till".
file { '/srv/till/README':
  ensure  => file,
  content => "Saturday till\n",
  require => File['/srv/till'],
}

file { '/srv/till':
  ensure  => directory,
  owner   => 'otieno',
  mode    => '0750',
  require => User['otieno'],
}

user { 'otieno':
  ensure => present,
}
