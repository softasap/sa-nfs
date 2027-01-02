import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_nfs_utils_installed(host):
    assert host.package('nfs-utils').is_installed


def test_exports_file(host):
    exports = host.file('/etc/exports')

    assert exports.exists
    assert '/srv/nfs/molecule' in exports.content_string
