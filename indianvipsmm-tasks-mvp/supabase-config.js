// Shared Supabase client config for TaskMintra (public publishable key only)
window.TASKMINTRA_SUPABASE_URL = "https://gpdlrvqucyqabzrrobvp.supabase.co";
window.TASKMINTRA_SUPABASE_KEY = "sb_publishable_bdkaLMOMniwMpBvjLgMKgA_s2zA_-IK";

window.createTaskMintraClient = function () {
  return window.supabase.createClient(
    window.TASKMINTRA_SUPABASE_URL,
    window.TASKMINTRA_SUPABASE_KEY
  );
};
