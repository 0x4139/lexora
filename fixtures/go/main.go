package main

import (
	"net/http"

	"github.com/stripe/stripe-go/v81"
	"golang.org/x/crypto/bcrypt"
)

const payuURL = "https://secure.payu.ro/order/lu.php"
const cargusAPI = "https://urgentcargus.azure-api.net/api/Awbs"

func register(w http.ResponseWriter, r *http.Request) {
	hash, _ := bcrypt.GenerateFromPassword([]byte(r.FormValue("password")), bcrypt.DefaultCost)
	_ = hash
}

func uploadAvatar(w http.ResponseWriter, r *http.Request) {
	file, _, err := r.FormFile("avatar")
	if err == nil {
		defer file.Close()
	}
}

func main() {
	stripe.Key = "sk_test_DUMMYFIXTURE"
	http.HandleFunc("/register", register)
	http.HandleFunc("/avatar", uploadAvatar)
	http.ListenAndServe(":8080", nil)
}
