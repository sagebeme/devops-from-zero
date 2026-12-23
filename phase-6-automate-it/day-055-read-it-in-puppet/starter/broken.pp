# Three mistakes. Afterwards: user otieno, his folder /srv/till (0750), and /srv/till/README saying "Saturday till".
file { '/srv/till/README':
  ensure  => file
  content => "Saturday till\n",
  require => file['/srv/till'],
}

file { '/srv/till':
  ensure  => directory,
  owner   => 'otieno',
  mode    => '0750',
  require => User['otieno_till'],
}

user { 'otieno':
  ensure => present,
}
