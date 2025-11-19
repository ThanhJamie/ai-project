export interface HardwareResources {
    ram_total_gb: number;
    ram_available_gb: number;
    vram_gb: number;
    gpu_name: string;
}

export interface HardwareInfo {
    resources: HardwareResources;
    suggested_model: string;
}

export interface PRSubmission {
    diff_text?: string;
    pr_url?: string;
    model?: string;
}

export interface JobStatus {
    job_id: string;
    status: 'queued' | 'processing' | 'completed' | 'failed';
    created_at: string;
    updated_at?: string;
    message?: string;
    result?: any;
    error?: any;
}
