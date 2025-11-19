import React, { useState } from 'react';
import { submitPR } from '../api';

interface InputFormProps {
    selectedModel: string;
    onJobSubmitted: (jobId: string) => void;
}

const InputForm: React.FC<InputFormProps> = ({ selectedModel, onJobSubmitted }) => {
    const [inputType, setInputType] = useState<'text' | 'url'>('text');
    const [diffText, setDiffText] = useState('');
    const [prUrl, setPrUrl] = useState('');
    const [submitting, setSubmitting] = useState(false);
    const [error, setError] = useState<string | null>(null);

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        
        if (inputType === 'text' && !diffText.trim()) {
            setError('Please paste a git diff.');
            return;
        }
        if (inputType === 'url' && !prUrl.trim()) {
            setError('Please enter a PR URL.');
            return;
        }

        setSubmitting(true);
        setError(null);

        try {
            const payload = inputType === 'text' 
                ? { diff_text: diffText, model: selectedModel }
                : { pr_url: prUrl, model: selectedModel };
                
            const result = await submitPR(payload);
            onJobSubmitted(result.job_id);
        } catch (err) {
            setError('Failed to submit PR review. Please check your input.');
            console.error(err);
        } finally {
            setSubmitting(false);
        }
    };

    return (
        <div className="input-form-container">
            <h3>Submit Code for Review</h3>
            
            <div className="input-tabs">
                <button 
                    className={`tab-btn ${inputType === 'text' ? 'active' : ''}`}
                    onClick={() => setInputType('text')}
                    type="button"
                >
                    Paste Diff
                </button>
                <button 
                    className={`tab-btn ${inputType === 'url' ? 'active' : ''}`}
                    onClick={() => setInputType('url')}
                    type="button"
                >
                    PR URL
                </button>
            </div>

            <form onSubmit={handleSubmit}>
                {inputType === 'text' ? (
                    <textarea
                        value={diffText}
                        onChange={(e) => setDiffText(e.target.value)}
                        placeholder="Paste your git diff here..."
                        rows={15}
                        className="diff-input"
                        style={{ width: '100%', fontFamily: 'monospace' }}
                    />
                ) : (
                    <input
                        type="url"
                        value={prUrl}
                        onChange={(e) => setPrUrl(e.target.value)}
                        placeholder="https://github.com/owner/repo/pull/123"
                        className="url-input"
                    />
                )}
                
                {error && <div className="error" style={{ color: 'var(--error-color)' }}>{error}</div>}
                
                <button type="submit" disabled={submitting}>
                    {submitting ? 'Submitting...' : 'Start Review'}
                </button>
            </form>
        </div>
    );
};

export default InputForm;
