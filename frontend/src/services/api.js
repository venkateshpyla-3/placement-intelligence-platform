import axios from "axios";

const api = axios.create({
    baseURL: import.meta.env.VITE_API_URL,
});

export const createUser = async (userData) => {
  const response = await api.post("/users/", userData);
  return response.data;
};

export const getUser = async (userId) => {
  const response = await api.get(`/users/${userId}`);
  return response.data;
};

export const getUserResumes = async (userId) => {
  const response = await api.get(`/users/${userId}/resumes/`);
  return response.data;
};

export const createResume = async (userId, fileName) => {
  const response = await api.post(`/users/${userId}/resumes/`, {
    file_name: fileName,
  });
  return response.data;
};

export const uploadResume = async (resumeId, file) => {
  const formData = new FormData();
  formData.append("file", file);

  const response = await api.post(
    `/resumes/${resumeId}/upload-file/`,
    formData
  );

  return response.data;
};

export const matchResume = async (resumeId, jobText = null, jobFile = null) => {
  const formData = new FormData();

  if (jobFile) {
    formData.append("job_file", jobFile);
  } else if (jobText) {
    formData.append("job_text", jobText);
  }

  const response = await api.post(
    `/resumes/${resumeId}/match/`,
    formData
  );

  return response.data;
};


export const generateLearningPath = async (skill) => {
  const response = await api.post("/ai/learning-path", { skill });
  return response.data;
};

export const generateLearningResources = async (skill) => {
  const response = await api.post("/ai/learning-resources", { skill });
  return response.data;
};

export const generateSkillRevision = async (skill) => {
  const response = await api.post("/ai/skill-revision", { skill });
  return response.data;
};

export const generateInterviewPreparation = async (skill, jobDescription) => {
  const response = await api.post("/ai/interview-preparation", {
    skill,
    job_description: jobDescription,
  });

  return response.data;
};

export const generateProjectIdeas = async (analysis, jobDescription) => {
  const response = await api.post("/ai/project-ideas", {
    matched_skills: analysis.matched_skills,
    missing_skills: analysis.missing_skills,
    extra_skills: analysis.extra_skills,
    job_description: jobDescription,
  });

  return response.data;
};

export const generateResumeOptimization = async (resumeId, analysis, jobDescription) => {
  const response = await api.post("/ai/resume-optimization", {
    resume_id: resumeId,
    job_description: jobDescription,
    analysis: analysis,
  });

  return response.data;
};

export const batchMatch = async (jobText = null, jobFile = null, resumeFiles = []) => {
  const formData = new FormData();

  if (jobFile) {
    formData.append("job_file", jobFile);
  } else {
    formData.append("job_text", jobText);
  }

  resumeFiles.forEach((file) => {
    formData.append("resume_files", file);
  });

  const response = await api.post(
    "/batch-match/",
    formData
  );

  return response.data;
};

export const exportScreeningResults = async (results) => {
  const response = await api.post(
    "/batch-match/export/",
    results,
    {
      responseType: "blob",
    }
  );

  return response.data;
};

export default api;