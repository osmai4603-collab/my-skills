package scheduler

import "testing"

func TestValidateWriteSetRequiresDeclaredRoleScope(t *testing.T) {
	tests := []struct {
		name       string
		writeSet   []string
		writeScope []string
		wantError  bool
	}{
		{name: "within recursive scope", writeSet: []string{"src/backend/handlers/user.go"}, writeScope: []string{"src/backend/**"}},
		{name: "scope root", writeSet: []string{"src/backend"}, writeScope: []string{"src/backend/**"}},
		{name: "outside scope", writeSet: []string{"src/frontend/app.go"}, writeScope: []string{"src/backend/**"}, wantError: true},
		{name: "path traversal", writeSet: []string{"src/backend/../backend/secrets"}, writeScope: []string{"src/backend/**"}, wantError: true},
		{name: "absolute path", writeSet: []string{"/etc/passwd"}, writeScope: []string{"**"}, wantError: true},
		{name: "empty write set", writeScope: []string{"src/backend/**"}, wantError: true},
		{name: "missing scope", writeSet: []string{"src/backend/app.go"}, wantError: true},
		{name: "work-package grant", writeSet: []string{"product/brief.json"}, writeScope: []string{workPackageGrantedScope}},
		{name: "invalid wildcard", writeSet: []string{"src/backend/app.go"}, writeScope: []string{"src/*/backend"}, wantError: true},
		{name: "rejects unused malformed scope", writeSet: []string{"src/backend/app.go"}, writeScope: []string{"src/backend/**", "src/*/backend"}, wantError: true},
	}
	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			err := ValidateWriteSet(test.writeSet, test.writeScope)
			if (err != nil) != test.wantError {
				t.Fatalf("ValidateWriteSet() error = %v, wantError %t", err, test.wantError)
			}
		})
	}
}

func TestScopesOverlapHandlesRecursiveAndMalformedScopesConservatively(t *testing.T) {
	tests := []struct {
		name  string
		left  []string
		right []string
		want  bool
	}{
		{name: "same recursive scope", left: []string{"src/backend/**"}, right: []string{"src/backend/**"}, want: true},
		{name: "nested recursive scope", left: []string{"src/**"}, right: []string{"src/backend/**"}, want: true},
		{name: "disjoint sibling scopes", left: []string{"src/backend/**"}, right: []string{"src/frontend/**"}},
		{name: "cross-root scopes", left: []string{"src/backend/**"}, right: []string{"db/migrations/**"}},
		{name: "dynamic work-package grant overlaps conservatively", left: []string{workPackageGrantedScope}, right: []string{"src/**"}, want: true},
		{name: "malformed scope overlaps conservatively", left: []string{"src/*"}, right: []string{"src/backend/**"}, want: true},
	}
	for _, test := range tests {
		t.Run(test.name, func(t *testing.T) {
			if got := ScopesOverlap(test.left, test.right); got != test.want {
				t.Fatalf("ScopesOverlap(%v, %v) = %t, want %t", test.left, test.right, got, test.want)
			}
		})
	}
}
