import json
import os.path
import subprocess

import pkg_resources

from pre_commit_mirror_maker.languages import ADDITIONAL_DEPENDENCIES
from pre_commit_mirror_maker.languages import LIST_VERSIONS


EXCLUDED_EXTENSIONS = ('.pyc',)


def format_files(src: str, dest: str, **fmt_vars: str) -> None:
    """Copies all files inside src into dest while formatting the contents
    of the files into the output.

    For example, a file with the following contents:

    {foo} bar {baz}

    and the vars {'foo': 'herp', 'baz': 'derp'}

    will end up in the output as

    herp bar derp
    :param text src: Source directory.
    :param text dest: Destination directory.
    :param dict fmt_vars: Vars to format into the files.
    """
    for root, dirs, files in os.walk(src):
        # Calculate the relative path from src
        rel_path = os.path.relpath(root, src)
        
        # Create the corresponding directory in dest
        if rel_path == '.':
            dest_dir = dest
        else:
            dest_dir = os.path.join(dest, rel_path)
        
        if not os.path.exists(dest_dir):
            os.makedirs(dest_dir)
        
        # Process each file
        for file in files:
            # Skip excluded extensions
            if any(file.endswith(ext) for ext in EXCLUDED_EXTENSIONS):
                continue
            
            src_file = os.path.join(root, file)
            dest_file = os.path.join(dest_dir, file)
            
            # Read, format, and write the file
            with open(src_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Format the content with the provided variables
            formatted_content = content.format(**fmt_vars)
            
            with open(dest_file, 'w', encoding='utf-8') as f:
                f.write(formatted_content)


def _commit_version(
        repo: str, *,
        language: str,
        version: str,
        **fmt_vars: str,
) -> None:
    # 'all' writes the .version and .pre-commit-hooks.yaml files
    for lang in ('all', language):
        src = pkg_resources.resource_filename('pre_commit_mirror_maker', lang)
        format_files(src, repo, language=language, version=version, **fmt_vars)

    hooks_yaml = os.path.join(repo, 'hooks.yaml')
    if os.path.exists(hooks_yaml):
        os.remove(hooks_yaml)

    def git(*cmd: str) -> None:
        subprocess.check_call(('git', '-C', repo) + cmd)

    # Commit and tag
    git('add', '.')
    git('commit', '-m', f'Mirror: {version}')
    git('tag', f'v{version}')


def make_repo(repo: str, *, language: str, name: str, **fmt_vars: str) ->None:
    """TODO: Implement this function"""
    pass
