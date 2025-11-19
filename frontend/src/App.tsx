import { useState } from "react";
import "./App.css";
import Home from "./components/Home";
import InputForm from "./components/InputForm";
import ResultView from "./components/ResultView";

function App() {
  const [selectedModel, setSelectedModel] = useState<string>("");
  const [currentJobId, setCurrentJobId] = useState<string | null>(null);

  const handleModelSelect = (model: string) => {
    setSelectedModel(model);
  };

  const handleJobSubmitted = (jobId: string) => {
    setCurrentJobId(jobId);
  };

  const handleReset = () => {
    setCurrentJobId(null);
  };

  return (
    <div className="app-container">
      <header>
        <h1>Privacy-Centric Code Review Assistant</h1>
      </header>

      <main>
        {!currentJobId ? (
          <>
            <Home onModelSelect={handleModelSelect} />
            <InputForm
              selectedModel={selectedModel}
              onJobSubmitted={handleJobSubmitted}
            />
          </>
        ) : (
          <ResultView jobId={currentJobId} onReset={handleReset} />
        )}
      </main>
    </div>
  );
}

export default App;
