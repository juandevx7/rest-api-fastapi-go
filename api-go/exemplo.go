package main

import (
  "fmt"
  "log"
  "net/http"
)

func handler(w http.ResponseWriter,r*http.Request) {
  fmt.Fprintf(w, "Eu sou o %s do CEST", r.URL.Path[1:])
}

func main() {
  http.HandleFunc("/", handler)
  log.Fatal(http.ListenAndServe(":4000",nil))
}
