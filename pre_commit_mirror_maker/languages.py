import json
import subprocess
import urllib.request
from typing import List

from packaging import version


def ruby_get_package_versions(package_name: str) ->List[str]:
    """TODO: Implement this function"""
    pass


def node_get_package_versions(package_name: str) ->List[str]:
    """TODO: Implement this function"""
    pass


def python_get_package_versions(package_name: str) ->List[str]:
    """TODO: Implement this function"""
    pass


def rust_get_package_versions(package_name: str) -> List[str]:
    url = f'https://crates.io/api/v1/crates/{package_name}'
    resp = json.load(urllib.request.urlopen(url))
    return list(reversed([version['num'] for version in resp['versions']]))


def node_get_additional_dependencies(package_name: str, package_version: str
def node_get_additional_dependencies(package_name: str, package_version: str
    ) ->List[str]:
    """TODO: Implement this function"""
    """TODO: Implement this function"""
    pass

def rust_get_additional_dependencies(
        package_name: str, package_version: str,
) -> List[str]:
    return [f'cli:{package_name}:{package_version}']


LIST_VERSIONS = {
    'node': node_get_package_versions,
    'python': python_get_package_versions,
    'ruby': ruby_get_package_versions,
    'rust': rust_get_package_versions,
}

ADDITIONAL_DEPENDENCIES = {
    'node': node_get_additional_dependencies,
    'rust': rust_get_additional_dependencies,
}
