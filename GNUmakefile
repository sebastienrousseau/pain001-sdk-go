# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# The Unix install contract (PREFIX / DESTDIR). GNU make reads this file
# before Makefile; `include Makefile` keeps every developer target
# (`make check`, `make test`, `make fuzz`, ...) available.
#
# pain001-sdk-go is a Go library module with no CLI executable, so there
# is no binary, shell completions or manpage to generate or install.
# `make install` stages the module's documentation and licence files
# under $(DESTDIR)$(PREFIX)/share/doc/pain001-sdk-go for source or
# vendor distributions; `make uninstall` removes them cleanly.

.DEFAULT_GOAL := check

include Makefile

PREFIX  ?= /usr/local
DESTDIR ?=
DOCDIR   = $(DESTDIR)$(PREFIX)/share/doc/pain001-sdk-go
DOCFILES = README.md CHANGELOG.md LICENSE LICENSE-APACHE LICENSE-MIT SECURITY.md

.PHONY: install uninstall install-smoke

install: build
	install -d "$(DOCDIR)"
	install -m 0644 $(DOCFILES) "$(DOCDIR)/"

uninstall:
	for f in $(DOCFILES); do rm -f "$(DOCDIR)/$$f"; done
	rmdir "$(DOCDIR)" 2>/dev/null || true

install-smoke:
	@set -e; stage="$$(mktemp -d)"; trap 'rm -rf "$$stage"' EXIT; \
	$(MAKE) --no-print-directory install DESTDIR="$$stage" PREFIX=/usr >/dev/null; \
	for f in $(DOCFILES); do \
		test -f "$$stage/usr/share/doc/pain001-sdk-go/$$f" || { echo "install-smoke: missing $$f" >&2; exit 1; }; \
	done; \
	$(MAKE) --no-print-directory uninstall DESTDIR="$$stage" PREFIX=/usr >/dev/null; \
	left="$$(find "$$stage" -type f)"; \
	[ -z "$$left" ] || { echo "install-smoke: uninstall left $$left" >&2; exit 1; }; \
	echo "install-smoke: install and uninstall are clean under DESTDIR"
