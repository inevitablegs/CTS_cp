from setuptools import setup, find_packages

setup(
    name='circle-to-search-enhanced',
    version='0.1.0',
    author='Your Name',
    author_email='your.email@example.com',
    description='An enhanced version of the Circle to Search application with improved OCR and UI features.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/yourusername/circle-to-search-enhanced',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    include_package_data=True,
    install_requires=[
        'PySide6',
        'easyocr',
        'mss',
        'Pillow',
        'numpy',
        'asyncio',
        'winsdk'
    ],
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
)