package scheduler

import (
	"fmt"
	"path"
	"strings"
)

const workPackageGrantedScope = "authorized product-artifact paths explicitly granted by the work package"

func ValidateWriteSet(writeSet, writeScope []string) error {
	if len(writeSet) == 0 {
		return fmt.Errorf("role-scoped work package requires an explicit write_set")
	}
	if err := ValidateWriteScope(writeScope); err != nil {
		return err
	}

	for _, target := range writeSet {
		normalizedTarget, err := normalizePath(target)
		if err != nil {
			return fmt.Errorf("invalid write_set path %q: %w", target, err)
		}
		allowed := false
		for _, scope := range writeScope {
			if scope == workPackageGrantedScope {
				allowed = true
				break
			}
			prefix, recursive, err := parseScope(scope)
			if err != nil {
				return fmt.Errorf("invalid role write_scope %q: %w", scope, err)
			}
			if normalizedTarget == prefix || (recursive && strings.HasPrefix(normalizedTarget, prefix+"/")) {
				allowed = true
				break
			}
		}
		if !allowed {
			return fmt.Errorf("write_set path %q is outside role write_scope", target)
		}
	}
	return nil
}

func ValidateWriteScope(writeScope []string) error {
	if len(writeScope) == 0 {
		return fmt.Errorf("role has no declared write_scope")
	}
	for _, scope := range writeScope {
		if scope == workPackageGrantedScope {
			continue
		}
		if _, _, err := parseScope(scope); err != nil {
			return fmt.Errorf("invalid role write_scope %q: %w", scope, err)
		}
	}
	return nil
}

func ScopesOverlap(left, right []string) bool {
	for _, a := range left {
		for _, b := range right {
			if a == workPackageGrantedScope || b == workPackageGrantedScope {
				return true
			}
			aPrefix, _, aErr := parseScope(a)
			bPrefix, _, bErr := parseScope(b)
			if aErr != nil || bErr != nil {
				return true
			}
			if aPrefix == bPrefix || strings.HasPrefix(aPrefix, bPrefix+"/") || strings.HasPrefix(bPrefix, aPrefix+"/") {
				return true
			}
		}
	}
	return false
}

func normalizePath(value string) (string, error) {
	if value == "" || strings.TrimSpace(value) != value || strings.Contains(value, "\\") ||
		strings.ContainsAny(value, "*?[]:") || path.IsAbs(value) {
		return "", fmt.Errorf("expected a relative literal path")
	}
	withoutTrailingSlash := strings.TrimSuffix(value, "/")
	for _, segment := range strings.Split(withoutTrailingSlash, "/") {
		if segment == "" || segment == "." || segment == ".." {
			return "", fmt.Errorf("path must not contain empty, . or .. segments")
		}
	}
	return path.Clean(withoutTrailingSlash), nil
}

func parseScope(scope string) (prefix string, recursive bool, err error) {
	if scope == "" || strings.TrimSpace(scope) != scope || strings.Contains(scope, "\\") {
		return "", false, fmt.Errorf("expected a non-empty relative path")
	}
	recursive = strings.HasSuffix(scope, "/**")
	if strings.Contains(scope, "*") && !recursive {
		return "", false, fmt.Errorf("only a terminal /** wildcard is supported")
	}
	if recursive {
		scope = strings.TrimSuffix(scope, "/**")
	}
	prefix, err = normalizePath(scope)
	if err != nil {
		return "", false, err
	}
	return prefix, recursive, nil
}
