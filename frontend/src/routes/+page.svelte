<script lang="ts">
  // Configuration State
  let baseUrl = "http://127.0.0.1:8080/v1"; // Default (e.g., LM Studio)
  let apiKey = "";
  let model = "qwen3.5-0.8b.gguf";

  // Chat State
  let messages = [
    { role: "system", content: "You are a helpful AI assistant." }
  ];
  let userInput = "";
  let isLoading = false;

  async function sendMessage() {
    if (!userInput.trim()) return;

    // Add user message to UI
    messages = [...messages, { role: "user", content: userInput }];
    const currentInput = userInput;
    userInput = "";
    isLoading = true;

    try {
      const response = await fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          base_url: baseUrl,
          api_key: apiKey,
          model: model,
          messages: messages
        })
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || "Failed to fetch response");
      }

      // Initialize assistant message
      messages = [...messages, { role: "assistant", content: "" }];
      
      // Process streaming response
      const reader = response.body.getReader();
      const decoder = new TextDecoder("utf-8");
      let accumulatedContent = "";
      
      while (true) {
        const { done, value } = await reader.read();
        if (done) break;
        
        const chunk = decoder.decode(value);
        accumulatedContent += chunk;
        
        // Update the last message (assistant) with accumulated content
        messages = [
          ...messages.slice(0, messages.length - 1),
          { role: "assistant", content: accumulatedContent }
        ];
      }
      
    } catch (error) {
      console.error("Error:", error);
      messages = [...messages, { role: "system", content: `Error: ${error.message}` }];
    } finally {
      isLoading = false;
    }
  }
</script>

<main class="container">
  <aside class="sidebar">
    <h2>Settings</h2>
    
    <label for="baseUrl">Endpoint URL:</label>
    <input type="text" id="baseUrl" bind:value={baseUrl} placeholder="https://api.openai.com/v1" />

    <label for="apiKey">API Key:</label>
    <input type="password" id="apiKey" bind:value={apiKey} placeholder="sk-..." />

    <label for="model">Model Name:</label>
    <input type="text" id="model" bind:value={model} placeholder="gpt-3.5-turbo" />
  </aside>

  <section class="chat-area">
    <div class="messages">
      {#each messages as message}
        {#if message.role !== 'system' || message.content.startsWith('Error')}
          <div class="message {message.role}">
            <strong>{message.role === 'user' ? 'You' : 'AI'}:</strong>
            <p>{message.content}</p>
          </div>
        {/if}
      {/each}
      {#if isLoading}
        <div class="message assistant"><p><em>Thinking...</em></p></div>
      {/if}
    </div>

    <div class="input-area">
      <input 
        type="text" 
        bind:value={userInput} 
        on:keydown={(e) => e.key === 'Enter' && sendMessage()}
        placeholder="Type your message here..."
        disabled={isLoading}
      />
      <button on:click={sendMessage} disabled={isLoading}>Send</button>
    </div>
  </section>
</main>

<style>
  :global(body) {
    font-family: system-ui, -apple-system, sans-serif;
    margin: 0;
    padding: 0;
    background-color: #f4f4f9;
  }

  .container {
    display: flex;
    height: 100vh;
  }

  .sidebar {
    width: 300px;
    background: #2c3e50;
    color: white;
    padding: 20px;
    display: flex;
    flex-direction: column;
    gap: 10px;
  }

  .sidebar input {
    padding: 8px;
    border-radius: 4px;
    border: none;
    margin-bottom: 10px;
  }

  .chat-area {
    flex-grow: 1;
    display: flex;
    flex-direction: column;
    padding: 20px;
  }

  .messages {
    flex-grow: 1;
    overflow-y: auto;
    display: flex;
    flex-direction: column;
    gap: 10px;
    margin-bottom: 20px;
  }

  .message {
    padding: 12px;
    border-radius: 8px;
    max-width: 80%;
  }

  .message.user {
    background: #007bff;
    color: white;
    align-self: flex-end;
  }

  .message.assistant {
    background: #e9ecef;
    color: black;
    align-self: flex-start;
  }

  .input-area {
    display: flex;
    gap: 10px;
  }

  .input-area input {
    flex-grow: 1;
    padding: 12px;
    border: 1px solid #ccc;
    border-radius: 4px;
    font-size: 16px;
  }

  .input-area button {
    padding: 12px 24px;
    background: #28a745;
    color: white;
    border: none;
    border-radius: 4px;
    cursor: pointer;
    font-size: 16px;
  }

  .input-area button:disabled {
    background: #6c757d;
  }
</style>
