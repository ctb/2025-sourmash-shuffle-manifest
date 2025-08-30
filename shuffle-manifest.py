#! /usr/bin/env python
"""
Shuffle a manifest from a database.
"""

import sys
import argparse
import sourmash
import random


def main():
    p = argparse.ArgumentParser()
    p.add_argument('db')
    p.add_argument('-o', '--output', help='save manifest to this file',
                   required=True)
    p.add_argument('--seed', default=None, type=int,
                   help='random number seed (default: random ;))')
    args = p.parse_args()

    db = sourmash.load_file_as_index(args.db)
    mf = db.manifest
    assert mf

    print(f'loaded a manifest with {len(mf)} rows')
    random.seed(args.seed)
    random.shuffle(mf.rows)

    mf.write_to_filename(args.output, database_format="csv", ok_if_exists=True)
    print(f'wrote shuffled manifest to {args.output}')


if __name__ == '__main__':
    sys.exit(main())
