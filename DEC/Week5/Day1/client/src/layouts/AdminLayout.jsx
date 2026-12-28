import React from "react";
import { Outlet, Link, useNavigate } from "react-router-dom";

const AdminLayout = () => {
  const navigate = useNavigate();

  const handelLogout = () => {
    // api
    localStorage.removeItem("token");
    navigate('/login')
  };

  return (
    <div className="flex min-h-screen">
      <div className="border w-[20%] flex flex-col gap-4 bg-amber-400 justify-between ">
        <div className="flex flex-col gap-4">
          {links.map((ele) => (
            <Link to={ele.path}>{ele.label}</Link>
          ))}
        </div>

        <button
          className="bg-red-500 py-4 cursor-pointer"
          onClick={handelLogout}
        >
          LogOut
        </button>
      </div>
      <Outlet />
    </div>
  );
};

export default AdminLayout;

const links = [
  { path: "/dashboard", label: "Dashboard" },
  { path: "/users", label: "Users" },
];
