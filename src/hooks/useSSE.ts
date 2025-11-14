import { useEffect, useRef } from 'react';

export function useSSE(url: string, onMessage: (data: any) => void) {
  const eventSourceRef = useRef<EventSource | null>(null);

  useEffect(() => {
    if (!url) return;

    const connectSSE = () => {
      try {
        const es = new EventSource(url);

        es.onmessage = (event) => {
          try {
            const data = JSON.parse(event.data);
            onMessage(data);
          } catch (error) {
            console.error('Error parsing SSE message:', error);
          }
        };

        es.onerror = (error) => {
          console.error('SSE error:', error);
          es.close();
          setTimeout(connectSSE, 5000);
        };

        eventSourceRef.current = es;
      } catch (error) {
        console.error('Error creating EventSource:', error);
        setTimeout(connectSSE, 5000);
      }
    };

    connectSSE();

    return () => {
      if (eventSourceRef.current) {
        eventSourceRef.current.close();
        eventSourceRef.current = null;
      }
    };
  }, [url, onMessage]);
}
