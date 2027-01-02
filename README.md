sa-nfs
======

[![Build Status](https://github.com/softasap/sa-nfs/workflows/CI/badge.svg?event=push)](https://github.com/softasap/sa-nfs/actions?query=workflow%3ACI)

Installs the NFS server from the distro repositories (apt on Debian/Ubuntu,
nfs-utils on EL from BaseOS, apk on Alpine), templates `/etc/exports` from
the `nfs_exports` variable, creates the exported directories and manages
the nfs server service (`nfs-kernel-server` on Debian/Ubuntu, `nfs-server`
on EL/Fedora, the `nfs` openrc initscript on Alpine).

Supported platforms: Ubuntu (jammy, noble), Debian (bookworm, trixie),
Rocky Linux 9, Alpine 3.19+ (nfs-utils 2.6.x from the community repo).

Example of usage:

Simple

```YAML

     - {
         role: "sa-nfs"
       }


```

Advanced

```YAML

     - {
         role: "sa-nfs",
         nfs_exports: [
           "/srv/nfs/molecule *(rw,sync,no_subtree_check)",
           "/srv/share 10.0.0.0/24(rw,sync)"
         ],
         nfs_rpcbind_state: "started",
         nfs_rpcbind_enabled: true
       }


```

Role variables (defaults, see `defaults/main.yml`):

| Variable | Default | Purpose |
|----------|---------|---------|
| `nfs_exports` | `[]` | Lines for `/etc/exports` — each entry is a full exports(5) line; the first token (export path) is auto-created |
| `nfs_rpcbind_state` | `started` | rpcbind service state (EL family) |
| `nfs_rpcbind_enabled` | `true` | rpcbind enabled at boot (EL family) |

On EL 9 with firewalld active, the role opens the `nfs` firewalld service
(NFSv4, port 2049/tcp) so loopback/remote mounts work.

In containers (`docker_test` defined) the role installs packages and
writes `/etc/exports` only — nfsd needs kernel support and containers
share the host kernel, so no service is started and `exportfs` is not run.

Usage with ansible galaxy workflow
----------------------------------

If you installed the `sa-nfs` role using the command


`
   ansible-galaxy install softasap.sa-nfs
`

the role will be available in the folder `roles/softasap.sa_nfs`
(with older galaxy clients: `library/softasap.sa_nfs`).
Please adjust the path accordingly.

```YAML

     - {
         role: "softasap.sa-nfs"
       }

```


Testing (molecule)
------------------

Tests run through the repo Poetry environment (molecule 25.1.0, ansible 2.18.x):

```
poetry install
make molecule-libvirt    # full cycle: ubuntu2404, debian13, rocky9, alpine319 (KVM/libvirt)
make molecule-docker     # full cycle: geerlingguy ubuntu2404 + ubuntu2604 containers
```

The libvirt (default) scenario exports `/srv/nfs/molecule` and the
acceptance check performs a REAL loopback NFSv4 mount of the export,
writes a marker file through the mount, reads it back and unmounts —
proving the server actually serves. The docker scenario is what GitHub
Actions runs (no KVM on runners); it checks package + `/etc/exports` +
layout only (no nfsd in containers).

CI/CD
-----

`.github/workflows/ci.yml` lints (yamllint + ansible-lint, via the Poetry env)
and runs the docker molecule scenario on pushes to master/develop and PRs.
`.github/workflows/release.yml` imports the role into Ansible Galaxy on
version tags — it needs the `GALAXY_API_KEY` repository secret
(sync with `make galaxy-secret`).

Copyright and license
---------------------

Code is dual licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) and the [MIT License] (http://opensource.org/licenses/MIT). Choose the one that suits you best.

Reach us:

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)

Join gitter discussion channel at [Gitter](https://gitter.im/softasap)

Discover other roles at  http://www.softasap.com/roles/registry_generated.html

visit our blog at http://www.softasap.com/blog/archive.html
