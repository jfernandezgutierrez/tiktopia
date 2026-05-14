import { createClient } from '@supabase/supabase-js'

const SUPABASE_URL = 'https://hsrawynzcmpujjlmxyoq.supabase.co'

// Service role key — solo para uso local en el admin, NUNCA subir a producción
const SUPABASE_SERVICE_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImhzcmF3eW56Y21wdWpqbG14eW9xIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc3ODczODU1OCwiZXhwIjoyMDk0MzE0NTU4fQ.ZtZiGUZQCx2mYid0ItBkXz-PATY_Plxo-BWLr-FHeU8'

export const supabase = createClient(SUPABASE_URL, SUPABASE_SERVICE_KEY)
