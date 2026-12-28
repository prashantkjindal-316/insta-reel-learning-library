#!/bin/sh
# Needs: npm i three@0.180 esbuild, in the folder given as $1. Writes the finished 3D files into business/tools.
here=$(cd "$(dirname "$0")" && pwd)
for f in biodata formphoto sandook mic station phone lane;do NODE_PATH="$1/node_modules" "$1/node_modules/.bin/esbuild" "$here/$f.js" --bundle --minify --format=iife --legal-comments=inline --outfile="$here/../../${f}3d.js" 2>&1 | grep -v '^$' ;done
