import axios from "axios";

const api = axios.create({
  baseURL: "http://127.0.0.1:8001",
  headers: {
    "Content-Type": "application/json",
  },
});

export const generateSQL = async (question, databaseType) => {
  const response = await api.post("/api/sql/generate", {
    question,
    database_type: databaseType,
  });

  return response.data;
};

export const executeSQL = async (sql, databaseType) => {
  const response = await api.post("/api/sql/execute", {
    sql,
    database_type: databaseType,
  });

  return response.data;
};

export default api;
