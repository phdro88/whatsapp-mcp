package main

import "testing"

func TestParseUserJID(t *testing.T) {
	cases := []struct {
		in      string
		want    string
		wantErr bool
	}{
		{in: "5511988881111", want: "5511988881111@s.whatsapp.net"},
		{in: "+55 11 98888-1111", want: "5511988881111@s.whatsapp.net"},
		{in: "5511988881111@s.whatsapp.net", want: "5511988881111@s.whatsapp.net"},
		{in: "", wantErr: true},
		{in: "não é telefone", wantErr: true},
	}

	for _, c := range cases {
		got, err := parseUserJID(c.in)
		if c.wantErr {
			if err == nil {
				t.Errorf("parseUserJID(%q) = %v, want error", c.in, got)
			}
			continue
		}
		if err != nil {
			t.Errorf("parseUserJID(%q) returned error: %v", c.in, err)
			continue
		}
		if got.String() != c.want {
			t.Errorf("parseUserJID(%q) = %q, want %q", c.in, got.String(), c.want)
		}
	}
}

func TestDigitsOnly(t *testing.T) {
	cases := []struct{ in, want string }{
		{in: "+55 31 9 9713-7159", want: "5531997137159"},
		{in: "5531997137159", want: "5531997137159"},
		{in: "sem número", want: ""},
	}

	for _, c := range cases {
		if got := digitsOnly(c.in); got != c.want {
			t.Errorf("digitsOnly(%q) = %q, want %q", c.in, got, c.want)
		}
	}
}

func TestParseGroupJID(t *testing.T) {
	cases := []struct{ in, want string }{
		{in: "120363123456789012", want: "120363123456789012@g.us"},
		{in: "120363123456789012@g.us", want: "120363123456789012@g.us"},
	}

	for _, c := range cases {
		got, err := parseGroupJID(c.in)
		if err != nil {
			t.Errorf("parseGroupJID(%q) returned error: %v", c.in, err)
			continue
		}
		if got.String() != c.want {
			t.Errorf("parseGroupJID(%q) = %q, want %q", c.in, got.String(), c.want)
		}
	}
}
