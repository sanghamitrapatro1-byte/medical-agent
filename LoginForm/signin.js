function loginUser() {

    const email = document.getElementById("email").value;

    localStorage.setItem("userEmail", email);

    window.location.href = "/dashboard";
}