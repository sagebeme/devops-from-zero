# Day 52's playbook, in Puppet: Nginx, its site from /work/duka.conf, the page, and the service.
package { 'nginx':
  ensure => installed,
}

file { '/etc/nginx/sites-available/duka':
  ensure  => file,
  source  => '/work/duka.conf',
  mode    => '0644',
  require => Package['nginx'],
}

file { '/etc/nginx/sites-enabled/duka':
  ensure  => link,
  target  => '/etc/nginx/sites-available/duka',
  require => File['/etc/nginx/sites-available/duka'],
}

file { '/var/www/html/index.html':
  ensure  => file,
  content => "<h1>Karibu</h1>\n",
  mode    => '0644',
  require => Package['nginx'],
}

service { 'nginx':
  ensure    => running,
  enable    => true,
  subscribe => [File['/etc/nginx/sites-available/duka'], File['/etc/nginx/sites-enabled/duka']],
}
