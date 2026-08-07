package main

import (
	"testing"

	"go.mau.fi/whatsmeow/types"
)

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

func TestNumberCheck(t *testing.T) {
	pn := types.JID{User: "553197137159", Server: types.DefaultUserServer}
	lid := types.JID{User: "128374651029384", Server: types.HiddenUserServer}

	cases := []struct {
		name           string
		resp           types.IsOnWhatsAppResponse
		wantJID        string
		wantLID        string
		wantRegistered bool
	}{
		{
			name:           "not registered",
			resp:           types.IsOnWhatsAppResponse{IsIn: false, JID: pn},
			wantRegistered: false,
		},
		{
			name:           "phone jid",
			resp:           types.IsOnWhatsAppResponse{IsIn: true, JID: pn},
			wantJID:        "553197137159@s.whatsapp.net",
			wantRegistered: true,
		},
		{
			name:           "lid with phone number alongside",
			resp:           types.IsOnWhatsAppResponse{IsIn: true, JID: lid, PhoneNumber: pn},
			wantJID:        "553197137159@s.whatsapp.net",
			wantLID:        "128374651029384@lid",
			wantRegistered: true,
		},
		{
			name:           "lid only",
			resp:           types.IsOnWhatsAppResponse{IsIn: true, JID: lid},
			wantLID:        "128374651029384@lid",
			wantRegistered: true,
		},
	}

	for _, c := range cases {
		got := numberCheck("+553197137159", c.resp)
		if got.Registered != c.wantRegistered {
			t.Errorf("%s: registered = %v, want %v", c.name, got.Registered, c.wantRegistered)
		}
		if got.JID != c.wantJID {
			t.Errorf("%s: jid = %q, want %q", c.name, got.JID, c.wantJID)
		}
		if got.LID != c.wantLID {
			t.Errorf("%s: lid = %q, want %q", c.name, got.LID, c.wantLID)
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
