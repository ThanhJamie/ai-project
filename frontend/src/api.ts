import axios from 'axios';
import type { HardwareInfo, PRSubmission, JobStatus } from './types';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
    baseURL: API_URL,
});

export const getHardwareInfo = async (): Promise<HardwareInfo> => {
    const response = await api.get<HardwareInfo>('/hardware');
    return response.data;
};

export const submitPR = async (submission: PRSubmission): Promise<{ job_id: string; status: string; model_used: string }> => {
    const response = await api.post('/submit_pr', submission);
    return response.data;
};

export const getJobStatus = async (jobId: string): Promise<JobStatus> => {
    const response = await api.get<JobStatus>(`/status/${jobId}`);
    return response.data;
};

export const getJobResult = async (jobId: string): Promise<JobStatus> => {
    const response = await api.get<JobStatus>(`/result/${jobId}`);
    return response.data;
};
