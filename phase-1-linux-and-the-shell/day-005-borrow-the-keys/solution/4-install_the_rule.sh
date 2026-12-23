# Check /work/3-one_job_only with visudo. Only if it's right, install it as /etc/sudoers.d/wanjiru, mode 440.
sudo visudo -cf /work/3-one_job_only && sudo install -m 440 /work/3-one_job_only /etc/sudoers.d/wanjiru
