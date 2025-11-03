import React, { useState, useEffect } from 'react';

function App() {
  const [departments, setDepartments] = useState([]);

  useEffect(() => {
    fetch('http://localhost:8000/departments/')
      .then(response => response.json())
      .then(data => setDepartments(data))
      .catch(error => console.error('Error fetching departments:', error));
  }, []);

  return (
    <div className="container mt-5">
      <h1>Departments and Names</h1>
      {departments.map(department => (
        <div key={department.id} className="card mb-4">
          <div className="card-header">
            <h2>{department.name}</h2>
          </div>
          <div className="card-body">
            <ul className="list-group">
              {department.names.map(name => (
                <li key={name.id} className="list-group-item">
                  {name.name}
                </li>
              ))}
            </ul>
          </div>
        </div>
      ))}
    </div>
  );
}

export default App;