import React from 'react';
import TopNav from './components/TopNav';
import SideNav from './components/SideNav';
import UserRoleManagement from './components/UserRoleManagement';
import CabBookingDispatch from './components/CabBookingDispatch';
import RealtimeTracking from './components/RealtimeTracking';
import PaymentProcessing from './components/PaymentProcessing';
import ReportingAnalytics from './components/ReportingAnalytics';
import FloatingSummaryBar from './components/FloatingSummaryBar';

function App() {
  return (
    <div className='bg-surface font-body text-on-surface overflow-hidden'>
      <TopNav />
      <SideNav />
      <main className='ml-72 pt-20 h-screen overflow-x-auto horizontal-canvas bg-surface scroll-smooth'>
        <div className='flex flex-row items-stretch h-full px-12 py-10 gap-24 min-w-[3200px]'>
          <UserRoleManagement />
          <CabBookingDispatch />
          <RealtimeTracking />
          <PaymentProcessing />
          <ReportingAnalytics />
        </div>
      </main>
      <FloatingSummaryBar />
    </div>
  );
}

export default App;
