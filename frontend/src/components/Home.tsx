import React, { useEffect, useState } from 'react';
import { getHardwareInfo } from '../api';
import type { HardwareInfo } from '../types';

interface HomeProps {
    onModelSelect: (model: string) => void;
}

const Home: React.FC<HomeProps> = ({ onModelSelect }) => {
    const [hardware, setHardware] = useState<HardwareInfo | null>(null);
    const [loading, setLoading] = useState<boolean>(true);
    const [error, setError] = useState<string | null>(null);
    const [selectedModel, setSelectedModel] = useState<string>('');

    useEffect(() => {
        const fetchHardware = async () => {
            try {
                const data = await getHardwareInfo();
                setHardware(data);
                setSelectedModel(data.suggested_model);
                onModelSelect(data.suggested_model);
            } catch (err) {
                setError('Failed to load hardware info');
                console.error(err);
            } finally {
                setLoading(false);
            }
        };

        fetchHardware();
    }, [onModelSelect]);

    const handleModelChange = (e: React.ChangeEvent<HTMLSelectElement>) => {
        const model = e.target.value;
        setSelectedModel(model);
        onModelSelect(model);
    };

    if (loading) return <div>Loading hardware info...</div>;
    if (error) return <div className="error">{error}</div>;

    return (
        <div className="home-container">
            <h2>System Hardware</h2>
            {hardware && (
                <div className="hardware-info">
                    <p><strong>RAM:</strong> {hardware.resources.ram_available_gb}GB / {hardware.resources.ram_total_gb}GB</p>
                    <p><strong>VRAM:</strong> {hardware.resources.vram_gb}GB</p>
                    <p><strong>GPU:</strong> {hardware.resources.gpu_name}</p>
                </div>
            )}

            <div className="model-selection">
                <label htmlFor="model-select">Select AI Model:</label>
                <select id="model-select" value={selectedModel} onChange={handleModelChange}>
                    <option value="codellama:7b-instruct-q4_K_M">CodeLlama 7B (Recommended for 8GB+ RAM)</option>
                    <option value="phi3:mini">Phi-3 Mini (Fast, Low Memory)</option>
                    <option value="tinyllama">TinyLlama (Very Low Memory)</option>
                </select>
                <p className="hint">Suggested: {hardware?.suggested_model}</p>
            </div>
        </div>
    );
};

export default Home;
