function validate(){
    const db_name="abc",db_pass="123";
    const name=document.getElementById('name').value;
    const pass=document.getElementById('password').value;
    console.log(name,pass)
    if(db_name===name&&db_pass===pass){
        alert("login succesfull")
    }else{
        alert("invalid user name or password")
    }
}
