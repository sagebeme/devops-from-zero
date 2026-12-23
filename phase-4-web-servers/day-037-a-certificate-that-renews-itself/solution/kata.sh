#!/usr/bin/env bash
# Kata: Did the Hook Run? Force a renewal; print "renewed" if the certificate's serial number changed, "same" if not.
# Only for the practice CA: never force renewals on a real server.
serial() {
  sudo openssl x509 -in /etc/letsencrypt/live/shop.duka.test/cert.pem -noout -serial
}
before=$(serial)
sudo certbot renew --force-renewal --no-random-sleep-on-renew > /dev/null 2>&1
if [[ "$(serial)" != "$before" ]]; then
  echo "renewed"
else
  echo "same"
fi
