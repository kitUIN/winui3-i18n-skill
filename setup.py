from setuptools import setup, find_packages
from os import path

# Read the README file for long description
this_directory = path.abspath(path.dirname(__file__))
with open(path.join(this_directory, 'README.md'), encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='winui3-i18n',
    version='1.1.5',
    author='kitUIN',
    author_email='kit_uin@outlook.com',
    description='Comprehensive WinUI3 internationalization development support with .resw file management',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/kitUIN/winui3-i18n-skill',
    packages=find_packages(exclude=['tests', 'tests.*', '*.tests', '*.tests.*']),
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: Developers',
        'Topic :: Software Development :: Localization',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Operating System :: OS Independent',
        'Environment :: Console',
    ],
    python_requires='>=3.7',
    install_requires=[
        # No external dependencies - uses standard library only
    ],
    entry_points={
        'console_scripts': [
            'resw=winui3_i18n.__init__:main'
        ],
    },
    include_package_data=True,
    keywords='winui3 i18n internationalization localization resw resources windows',
    project_urls={
        'Bug Reports': 'https://github.com/kitUIN/winui3-i18n-skill/issues',
        'Source': 'https://github.com/kitUIN/winui3-i18n-skill',
    },
)
