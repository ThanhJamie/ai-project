import React, { useEffect, useState } from 'react';
import { getJobStatus, getJobResult } from '../api';
import type { JobStatus } from '../types';

interface ResultViewProps {
    jobId: string;
    onReset: () => void;
}

const ResultView: React.FC<ResultViewProps> = ({ jobId, onReset }) => {
    const [status, setStatus] = useState<JobStatus | null>(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        const checkStatus = async () => {
            try {
                const jobStatus = await getJobStatus(jobId);
                setStatus(jobStatus);

                if (jobStatus.status === 'completed' || jobStatus.status === 'failed') {
                    setLoading(false);
                    // Stop polling if completed or failed
                    return true; 
                }
                return false;
            } catch (err) {
                console.error("Polling error:", err);
                setError("Failed to check job status");
                setLoading(false);
                return true; // Stop polling on error
            }
        };

        // Initial check
        checkStatus().then(shouldStop => {
            if (shouldStop) return;

            // Poll every 3 seconds
            const intervalId = setInterval(async () => {
                const stop = await checkStatus();
                if (stop) {
                    clearInterval(intervalId);
                    // Fetch full result if completed
                    try {
                        const resultData = await getJobResult(jobId);
                        setStatus(resultData);
                    } catch (e) {
                        console.error("Error fetching result:", e);
                    }
                }
            }, 3000);

            return () => clearInterval(intervalId);
        });
    }, [jobId]);

    if (error) {
        return (
            <div className="result-view error">
                <h3>Error</h3>
                <p>{error}</p>
                <button onClick={onReset}>Start Over</button>
            </div>
        );
    }

    if (loading || (status && status.status !== 'completed' && status.status !== 'failed')) {
        return (
            <div className="result-view loading">
                <h3>Review in Progress...</h3>
                <p>Status: {status?.status || 'Initializing'}</p>
                <div className="spinner"></div>
            </div>
        );
    }

    if (status?.status === 'failed') {
        return (
            <div className="result-view failed">
                <h3>Review Failed</h3>
                <p>Error: {JSON.stringify(status.error)}</p>
                <button onClick={onReset}>Try Again</button>
            </div>
        );
    }

    const comments = status?.result?.comments || [];
    const summary = status?.result?.summary || "No summary provided.";

    return (
        <div className="result-view completed">
            <h3>Review Results</h3>
            
            <div className="summary-section">
                <h4>Summary</h4>
                <p>{summary}</p>
            </div>

            <div className="comments-section">
                <h4>Detailed Comments</h4>
                {comments.length === 0 ? (
                    <p>No issues found! Great job.</p>
                ) : (
                    <ul className="comments-list">
                        {comments.map((comment: { line: number; type: string; content: string }, index: number) => (
                            <li key={index} className={`comment-item ${comment.type}`}>
                                <div className="comment-header">
                                    <span className="line-number">Line {comment.line}</span>
                                    <span className="comment-type">{comment.type.toUpperCase()}</span>
                                </div>
                                <p className="comment-content">{comment.content}</p>
                            </li>
                        ))}
                    </ul>
                )}
            </div>

            <button onClick={onReset} className="reset-btn">Start New Review</button>
        </div>
    );
};

export default ResultView;
