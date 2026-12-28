import React from "react";
import { Outlet, Navigate } from "react-router-dom";

const AuthRoutes = () => {
  const token = localStorage.getItem("token");

  if (token) {
    return <Navigate to="/dashboard" replace />;
  }

  return <Outlet />
};

export default AuthRoutes;
