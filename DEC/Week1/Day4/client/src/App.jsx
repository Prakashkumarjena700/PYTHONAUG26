import { useState } from "react";
import "./App.css";
import axios from "axios";

function App() {
  const [name, setName] = useState("");
  const [age, setAge] = useState("");
  const [salary, setSalary] = useState("");
  const [city, setCity] = useState("");
  const [gender, setGender] = useState("");

  const baseUrl = import.meta.env.VITE_BASE_URL;

  const handelSubmit = async () => {
    const posturl = baseUrl + "/employee/create";

    const payload = {
      name: name,
      age: Number(age),
      salary: Number(salary),
      city: city,
      gender: gender,
    };

    try {

      const res = await axios.post(posturl,payload)

      console.log(res.data);
      

    } catch (err) {
      console.log(err);
    }
  };

  return (
    <div>
      <h1>Employee</h1>

      <div>
        <input
          type="text"
          placeholder="Enter Emp name"
          onChange={(e) => setName(e.target.value)}
        />
        <input
          type="number"
          placeholder="Enter Emp Age"
          onChange={(e) => setAge(e.target.value)}
        />
        <input
          type="number"
          placeholder="Enter Emp Salary"
          onChange={(e) => setSalary(e.target.value)}
        />
        <input
          type="text"
          placeholder="Enter Emp City"
          onChange={(e) => setCity(e.target.value)}
        />

        <select onChange={(e) => setGender(e.target.value)}>
          <option value="">--Select--</option>
          <option value="male">Male</option>
          <option value="female">Female</option>
          <option value="other">Other</option>
        </select>

        <button onClick={handelSubmit}>Submit</button>
      </div>
    </div>
  );
}

export default App;
