import React from "react";
import { useNavigate } from "react-router-dom";

const Login = () => {
  const navigate = useNavigate()


  const handelSubmit = () => {
    const token = "asgasjfgauskfkgjafsh";

    if (token) {
      localStorage.setItem("token", token);
      navigate('/dashboard')
    }
  };

  return (
    <div>
      <h1>Form</h1>

      <button
        onClick={handelSubmit}
        className="bg-green-500 text-white px-10 py-3"
      >
        Submit
      </button>
    </div>
  );
};

export default Login;
