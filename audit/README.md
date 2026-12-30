# Evidence integrity checker

Run from the extracted showcase root using Python 3.9+ (standard library only):

    python audit/verify_manifest.py

The manifest covers the shipped documentation, verifier and sanitized records; it excludes itself and Git metadata. The checker rejects missing/modified/unexpected files, duplicate manifest keys, path traversal and symlinks. Verify a clean extraction before adding custom files.

The records contain selected aggregate quantities derived from original experimental records, with stable evidence IDs used in the documents. They deliberately omit raw prompts, tensor layouts, code, weight data, private paths and credentials. The underlying records remain private. A passing checksum detects changes relative to this manifest; a party able to replace both artifact and manifest could forge consistency. It does not establish independently reproduced experiments, provenance, accuracy or security. This is not a benchmark runner; third-party experimental reproduction requires controlled access to a separately approved executable protocol.
