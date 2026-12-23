import React, {createContext, useContext} from 'react';

export const AuditContext = createContext(false);
export const useAudit = () => useContext(AuditContext);
