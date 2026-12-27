#!/usr/bin/env bash

clear
rm -rf docs/build docs/autoapi

sphinx-build -b html docs docs/build/html


#
# Then view them with this:
# open docs/build/html/index.html
#
echo "view them with this:  'open docs/build/html/index.html'"
