import { createClient } from '@supabase/supabase-js'

const SUPABASE_URL = 'https://hsrawynzcmpujjlmxyoq.supabase.co'
const SUPABASE_ANON_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImhzcmF3eW56Y21wdWpqbG14eW9xIiwicm9sZSI6ImFub24iLCJpYXQiOjE3Nzg3Mzg1NTgsImV4cCI6MjA5NDMxNDU1OH0.IuIRPU4F2GeCZhKgDSCv3UvbGXQfs90F_c5QA32PXdM'

export const supabase = createClient(SUPABASE_URL, SUPABASE_ANON_KEY)
